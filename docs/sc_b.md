# Scenario

# Part I - first docker

## Download docker engine:

> browser

Go to official docker website / application development / Docker Engine
- We will be using Linux
- Docker desktop for Windows
- Remember about post-installation setup
- firewall problems (juefdabliu is nono, nftables are experimental)
- guide for iptables (we won't be covering that)

## Hello World
>terminal
- type `systemctl status docker` to see funny things
- `docker run hello-world` to start
  - docker pulls image from dockerhub
  - docker creates container based on pulled image
- `docker images` to list images
- mention "container vs image" on github
- short explanarion of difference
- `docker ps` and `docker ps -a` to see containers
- what is status of container
- `docker rm` to remove container
- `docker image rm` to remove image

## Web API
> vscode
- talk about webapi

> browser + terminal
- show webapi working
- show curling (in terminal type `curl -X POST localhost:8080/greeting -H 'Content-type:application-json' -d '{"name": "Marcin"}'`)
- we won't that automated

## Dockerfile
> vscode + terminal
- show first docker (explain) <!-- - `docker build .` untagged -->
- `docker build -t sb-hello:basic .` is ok <!-- - `docker run --name <name> <image>` unresponsive -->
- `docker run --name sb-app2-basic -p 127.0.0.1:9090:8080 -d sb-hello:basic` is ok
- `docker ps`
- talk about statuses

> browser + terminal <!-- - show that it is unresponsive -->
- go to http://localhost:9090/names
- in terminal type `curl -X POST localhost:9090/greeting -H 'Content-type:application-json' -d '{"name": "Marcin"}'`
- run another instance of the app: `docker run --name sb-app2-basic -p 9091:8080 -d sb-hello:basic`
- point out downloading all of the dependencies once again by Maven
- go to http://localhost:9091/names - there's nothing there, because its data is stored in other database running in other container

## cache.Dockerfile
> vscode + terminal
- we don't want maven to download everything everytime container is started
- show cache Dockerfile
- `docker build -t sb-hello:cache --file cache.Dockerfile .`
- `docker run --name sb-app-cache -p 9092:8080 -d sb-hello:cache`

> browser + terminal
- `curl -X POST localhost:9092/greeting -H 'Content-type:application-json' -d '{"name": "Marcin"}'`
- go to http://localhost:9092/names

> vscode + terminal
- `docker images`
- show size - size is even bigger then previously because maven downloaded dependencies
- talk about caching, change 'hello' to 'greetings' and build again - fast
- change pom.xml - slow

> Optional <br>
> vscode + terminal
> - `docker run -it --name sb-app-cache-2 -p 9093:8080  sb-hello:cache sh` for debugging

## multi.Dockerfile

- show multistage Docker
- `docker build -t sb-hello:multi --file multi.Dockerfile .`
- `docker run --name sb-app-multi -p 9093:8080 -d sb-hello:multi`

> browser + terminal
- `curl -X POST localhost:9093/greeting -H 'Content-type:application-json' -d '{"name": "Marcin"}'`
- go to http://localhost:9093/names
- `docker images` - size still big

> Optional <br>
> vscode + terminal
> - `docker build -t sb-hello:multi-builder --target builder --file multi.Dockerfile .`
> - `docker -it --name sb-app-multi-builder sb-hello:multi-builder` for debugging

## multi-temurin.Dockerfile
> vscode + terminal
- show temurin Dockerfile
- point out all the quirks
- `docker build -t sb-hello:multi-temurin --file multi-temurin.Dockerfile .`
- `docker images` - size small

## multi-multi.Dockerfile
- show last Dockerfile
- talk it through


# Part II - compose

> vscode

## structure of the project - frontend and db
- short word about micro services
- CORS
- show all 3 Dockerfiles
  
## first compose

`docker compose up`
> browser

See the app: http://localhost:8080/ or rather only its frontend. DB should crash because backend sends requests before it's ready to handle them.

> vscode

- `docker compose ps`
- `docker compose logs`
- `docker compose down`

## add healthcheck 

`docker compose up`

> browser

See the app: http://localhost:8080/

> vscode 

- `docker compose down`
- Let's see if our data is lost
- `docker compose up`

> browser

See the app: http://localhost:8080/

> vscode 

`docker compose down`

## add volume

`docker compose up`

> browser

See the app: http://localhost:8080/

> vscode 

`docker compose down`

## a little bit of security

- networks:
  - internal (db + backend) vs external (backend + frontend)
- .env file

`docker compose up`

> browser

See the app: http://localhost:8080/

> vscode 

`docker compose down`

# Part III - Wiki

> Browser

- there are loads of ready-to-use images, so let's together build our own wiki with monitoring system, so we know when it's down
- https://hub.docker.com/r/requarks/wiki - our base image
- https://docs.js.wiki/setup/installation#install-using-containers - simple docker-compose; let's copy it

> vscode
- paste in new directory
- `docker compose up`

> browser
- go to http://localhost:80/
- it works! Login as admin and show scale of this project
- let's add monitoring in case our wiki container stops and let's add healthcheck for our database as well as enviroment variables so our credentials aren't hardcoded
- search 'uptime kuma' and copy compose from https://uptimekuma.co/install-uptime-kuma-docker/ 

> vscode 
- `docker compose down`
- paste to compose the code, add .env with variables
- `docker compose up`

> browser
- http://localhost:3001/ - add new monitor - HTTP, URL: http://wiki:3000 (why wiki and not localhost? Because they're in an internal network, so kuma sees wiki as 'wiki' on port number 3000)

> vscode

- let's see what are the names so we could make some crash - `docker compose ps`
- let's make simulation of the crash - `docker stop part3-wiki-wiki-1` 

> browser 

- we see, that kuma works

> vscode

- let's start wiki container again - `docker start part3-wiki-wiki-1` 

You can also add reverse proxy using nginx. Complete example is on our GitHub - check it out if you want.

# Part IV - Kubernetes

Our video is quite long enough at this point so I will touch only the surface of the theory and focus more on the practical example.

## Features of orchestration tools
- high availability (application is always available to users)
- scalability (scale up and down fast)
- disaster recovery (restore from backup after crash)

## Architecture

<b>Control Plane</b> also called Master Node

Manage the overall state of the cluster:

kube-apiserver
The core component server that exposes the Kubernetes HTTP API.

etcd
Consistent and highly-available key value store for all API server data.

kube-scheduler
Looks for Pods not yet bound to a node, and assigns each Pod to a suitable node.

kube-controller-manager
Runs controllers to implement Kubernetes API behavior.

cloud-controller-manager (optional)
Integrates with underlying cloud provider(s).

<b>Node</b> also known as worker node

on every node, components maintaining running pods and providing the Kubernetes runtime environment are:

kubelet
Ensures that Pods are running, including their containers.

kube-proxy (optional)
Maintains network rules on nodes to implement Services.

Container runtime
Software responsible for running containers. Read Container Runtimes to learn more.

### Communication

Pod
- The smallest deployable unit in Kubernetes; it usually contains one main application container.
- Pods receive IP addresses that are generally reachable within the cluster.
- Pod IPs can change when Pods are replaced, so use a Service for stable access.

Service
- Provides a stable IP address and DNS name for a group of Pods.
- Routes traffic to Pods selected by labels.

Ingress
- Defines HTTP and HTTPS routing rules from outside the cluster to Services.
- Requires an Ingress Controller to implement those rules.

ConfigMap and Secret
- ConfigMaps store non-sensitive configuration; Secrets are intended for sensitive values.
- Secret values are Base64-encoded by default. Base64 is not encryption.
- Configuration can be provided to containers through environment variables or mounted files.

Deployment and StatefulSet
- A Deployment manages stateless application replicas through ReplicaSets.
- StatefulSets provide stable identities and storage associations for stateful workloads.
- StatefulSets do not provide database replication or data consistency by themselves.

Persistent storage

- A container’s writable filesystem is not a reliable place for data that must survive Pod replacement.
- Kubernetes volumes provide storage to containers; their lifetime depends on the volume type.
- PersistentVolumes and PersistentVolumeClaims are used to request storage that can outlive a Pod.

### PersistentVolumeClaim (PVC)

An application uses a PersistentVolumeClaim (PVC) to request persistent storage from Kubernetes. The PVC specifies the amount of storage and access mode it needs; Kubernetes binds it to a PersistentVolume (PV), either one that already exists or one created by a storage provisioner.

A Pod refers to the PVC in its `volumes` section, and a container mounts that volume at a path. In our example, PostgreSQL writes its database files to `/var/lib/postgresql/data` on a 1 GiB PVC. The data can survive replacement of the Pod as long as the PVC and its storage are retained. Deleting the PVC can cause the underlying data to be deleted, depending on the storage provider's reclaim policy. A PVC is not a backup.

## Minikube presentation: Spring Boot API and PostgreSQL

The exercise deploys the existing Spring Boot name-book API and PostgreSQL database from `examples/PART2-java-SpringBoot_hello-world_compose` to a local Minikube cluster. The Kubernetes resources are described by YAML files in `examples/PART4-kubernetes`. The existing frontend is not deployed; we will send requests to the API through the Ingress.

### Requirements

- Minikube, `kubectl`, and Docker CLI must be installed.
- The Docker Engine must be running before starting Minikube with the Docker driver (Docker Desktop on Windows/macOS, or the Docker service on Linux).
- `curl` is used to call the API; it is commonly available on Linux.
- Maven does not need to be installed on the host: the backend Dockerfile builds the application in a Maven / Java container.
- The first image builds need internet access to download base images and Maven dependencies.

No additional software is required if these tools are already installed. Do not install anything as part of this exercise unless a required tool is missing.

Run all commands below in Bash from the repository root (for example, in a Linux terminal).

### 1. Start Minikube and enable Ingress

Start the local Kubernetes cluster using Docker as its container runtime:

```bash
minikube start --driver=docker
```

Enable Minikube's NGINX Ingress Controller. An Ingress resource defines routing rules; the controller implements them:

```bash
minikube addons enable ingress
```

Check that Kubernetes reports a node:

```bash
kubectl get nodes
```

### 2. Build the images and load them into Minikube

Build the PostgreSQL image. Its Dockerfile copies `init.sql` into the image so the database table is created on first initialization:

```bash
docker build -t hw-db:1.0 ./examples/PART2-java-SpringBoot_hello-world_compose/db
```

Build the Spring Boot backend image. Maven compiles the application inside the Docker build:

```bash
docker build -t hw-backend:1.0 ./examples/PART2-java-SpringBoot_hello-world_compose/backend
```

Load both images into Minikube so the cluster can run them without pulling them from a registry:

```bash
minikube image load hw-db:1.0
minikube image load hw-backend:1.0
```

### 3. Review and apply the ConfigMap

`examples/PART4-kubernetes/configmap.yaml` defines non-sensitive settings: the PostgreSQL database and user, plus the JDBC URL and username used by Spring Boot. In `jdbc:postgresql://database:5432/helloworld`, `database` is the name of the Kubernetes Service, `5432` is PostgreSQL's port, and `helloworld` is the database name. Kubernetes DNS resolves the Service name `database` to its stable cluster address, so the backend can find PostgreSQL without knowing a Pod IP. This name is for communication inside the cluster; it is not a public DNS name.

Apply the ConfigMap before the Deployments that refer to it:

```bash
kubectl apply -f ./examples/PART4-kubernetes/configmap.yaml
```

`kubectl apply -f` creates or updates the Kubernetes resource described in the named YAML file.

### 4. Review and apply the Secret

`examples/PART4-kubernetes/secret.yaml` provides the database password to PostgreSQL and the backend. Its value is Base64-encoded, but Base64 is encoding, not encryption. Anyone who can read the Secret can decode the value. The sample password is only for this local demonstration.

Apply the Secret before the Deployments that refer to it:

```bash
kubectl apply -f ./examples/PART4-kubernetes/secret.yaml
```

### 5. Review and apply the database resources

`examples/PART4-kubernetes/database.yaml` contains three resources:

1. A PersistentVolumeClaim requesting 1 GiB of storage with `ReadWriteOnce` access. It can preserve database files when the Pod is replaced, but deleting the PVC can also delete the data, depending on the storage provider.
2. A Deployment that runs the `hw-db:1.0` image built earlier. `volumeMounts` mounts the PVC at PostgreSQL's data directory, `/var/lib/postgresql/data`. The container declares port 5432, and the environment variables come from the ConfigMap and Secret.
3. A Service named `database` that provides a stable in-cluster address for the PostgreSQL Pod. The backend uses this Service name in its JDBC URL.

The Service's `port: 5432` is the port other Pods use when connecting to the Service. Its `targetPort: postgres` points to the database container port named `postgres` (5432). Neither setting publishes the database directly to your host computer.

Check whether Minikube has a default StorageClass capable of provisioning storage for the PVC:

```bash
kubectl get storageclass
```

Apply the PVC, database Deployment, and Service:

```bash
kubectl apply -f ./examples/PART4-kubernetes/database.yaml
```

Wait for the Deployment controller to report that its rollout has completed and its desired Pod is available before creating the backend:

```bash
kubectl rollout status deployment/database --timeout=180s
```

This command waits up to 180 seconds for the Deployment rollout to complete; it exits with an error if the deadline expires. It checks Kubernetes Deployment status, not whether PostgreSQL can successfully answer a database query. The database manifest has no database-specific readiness probe.

### 6. Review and apply the backend resources

`examples/PART4-kubernetes/backend.yaml` contains a Deployment and a Service. The Deployment runs one replica of `hw-backend:1.0` and takes its datasource URL, username, and password from the ConfigMap and Secret.

Pay particular attention to the ports:

- The container declares a named port, `http`, with `containerPort: 8080`. This is the port on which the Spring Boot application listens inside the Pod; `containerPort` documents the container port and does not by itself expose it on your computer.
- The Service has `port: 8080`, which is the stable port other Kubernetes resources use to reach the Service. `targetPort: http` forwards that traffic to the container port named `http` (8080).
- The Ingress will send HTTP requests to the `backend` Service on port 8080. The request path is: client -> Ingress -> backend Service -> backend Pod. The backend then connects to PostgreSQL through the `database` Service on port 5432.

Apply the resources:

```bash
kubectl apply -f ./examples/PART4-kubernetes/backend.yaml
```

Wait up to 180 seconds for the backend Deployment rollout to complete:

```bash
kubectl rollout status deployment/backend --timeout=180s
```

As with the database, this reports Deployment rollout status; it is not an application-level health check. List the Deployments and Pods to inspect what Kubernetes created:

```bash
kubectl get deployments,pods
```

### 7. Review and apply the Ingress

`examples/PART4-kubernetes/ingress.yaml` defines an HTTP rule that sends requests for `/` to the `backend` Service on port 8080. It uses the NGINX Ingress Controller enabled in step 1.

Apply the Ingress:

```bash
kubectl apply -f ./examples/PART4-kubernetes/ingress.yaml
```

Check the Ingress resource and the address Kubernetes assigned:

```bash
kubectl get ingress
```

### 8. Send requests to the API with curl

kubectl port-forward -n ingress-nginx service/ingress-nginx-controller 18081:80
curl.exe http://127.0.0.1:18081/names

Save the Minikube node's IP in a Bash variable and construct the API URL:

```bash
MINIKUBE_IP=$(minikube ip)
API="http://${MINIKUBE_IP}"
```

List the names currently stored in PostgreSQL. `curl` sends an HTTP GET request:

```bash
curl --fail --show-error "${API}/names"
```

Add a name with an HTTP POST request. `-H` sets the JSON content type, and `--data` supplies the JSON request body:

```bash
curl --fail --show-error \
  -X POST \
  -H 'Content-Type: application/json' \
  --data '{"name":"Ada"}' \
  "${API}/greeting"
```

List the names again. Keep this response in mind; after deleting the database Pod, we will check that the name is still present:

```bash
curl --fail --show-error "${API}/names"
```

### 9. Simulate database Pod loss and verify recovery

There is no `kubectl stop` command. Instead, delete the database Pod to simulate its loss. The Deployment manages the Pod through a ReplicaSet and creates a replacement to maintain `replicas: 1`.

First, confirm that the database PVC is bound and see the current database Pod:

```bash
kubectl get pvc database-data
kubectl get pods -l app=database
```

Find the Pod name automatically, display it, and delete that Pod:

```bash
DB_POD=$(kubectl get pod -l app=database -o jsonpath='{.items[0].metadata.name}')
printf 'Deleting database Pod: %s\n' "$DB_POD"
kubectl delete pod "$DB_POD"
```

Watch the database Pods. Wait until the replacement Pod shows `1/1` and `Running`, then press Ctrl+C to stop watching:

```bash
kubectl get pods -l app=database --watch
```

The replacement Pod uses the same PVC, so PostgreSQL's files remain available. Request the name list again and confirm that `Ada` is still present:

```bash
curl --fail --show-error "${API}/names"
```

This demonstrates Pod replacement and persistent storage, not database high availability: while the database Pod is starting, requests may fail. If the Ingress address is not reachable with the Docker driver (for example, on some Windows setups), run `minikube tunnel` in a separate terminal. If it provides a different address, update the Bash variable, replacing the placeholder with that address:

```bash
API="http://<tunnel-address>"
```

### 10. Clean up

Delete the Ingress, backend resources, and database Deployment and Service:

```bash
kubectl delete -f ./examples/PART4-kubernetes/ingress.yaml
kubectl delete -f ./examples/PART4-kubernetes/backend.yaml
kubectl delete deployment database
kubectl delete service database
```

The database manifest also contains the PVC. Delete it **only if you intentionally want to remove the persistent database storage and its data**:

```bash
kubectl delete pvc database-data
```

Delete the configuration objects after the workloads are removed:

```bash
kubectl delete -f ./examples/PART4-kubernetes/secret.yaml
kubectl delete -f ./examples/PART4-kubernetes/configmap.yaml
```

Stop the Minikube cluster:

```bash
minikube stop
```

### Suggested presentation flow

1. Show the cluster node, Deployments, and Pods.
2. Explain how the ConfigMap and Secret provide configuration to the containers.
3. Trace the backend's connection to PostgreSQL through the `database` Service.
4. Explain the PVC and point out that deleting it may delete the database data.
5. Show how the Ingress routes an HTTP request to the backend Service.
6. Add a name through the API, delete the database Pod, and list the names again to demonstrate recovery and persistence.

For further reading, see the [Kubernetes Documentation](https://kubernetes.io/docs/home/) and [Minikube Documentation](https://minikube.sigs.k8s.io/docs/).
