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

- It turns out large amount of open source projects can be easily set up with docker compose and you can mix those projects to match your needs, you just need to follow guides in the documentation. In this part we will try to set up wiki pages with docs.js but we will mix things up by adding outside authentication (ory or something idk) or maybe caching (redis can do that I guess) or reverse proxy (nginex will do, but who needs that?).
- Show where to find instructions on how to set up things like those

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
- http://localhost:3001/ 

@@@@@@@@@@@@@@@@@@@ to be continued

> vscode

- show ready compose.yaml and compare it to indtructions

> At this point video will be probably long enough so in terms of Kibernetes we will be just scraytching surface

# Part IV - Kubernetes

> browser

## Installation 

- download Minikube https://minikube.sigs.k8s.io/docs/start 
- if kubectl wasn't installed with it, install it https://kubernetes.io/docs/tasks/tools/ 

## Short theory

> graphic

- pod
- node (worker/master)
  - control plane (master node)
- cluster 

- deployment (and replica set)
- service
- configmap
- secret 
- ingress 
- (there are more, but won't be discussed)

## Simple app (even simpler than in part I)

> vscode

- `minicube start` to start cluster
- `kubectl get nodes` we only have one node so its control-plane
- `kubectl create deployment` 
- `kubectl get deployments`
- `kubectl get pods`
- what was the difference again?
- `kubectl expose deployment` to create service
- `kubectl get services`
- what was the difference between service and deployment?
- `kubectl describe ...`

> browser

- `minikube service` to see efects
- what this commadn does not do

> vscode

- `kubectl scale` finnaly some orchestration
- `kubectl get deployment` again to see scaling
- `kubectl get rs` to see scaling?
- what was the difference difference between replicaset and deployment?
- `kubectl get pods` again to see ... scaling 
- you can delete things to
- `kubectl delete ...`
- `minicube delete --all` end of demonstration

> browser

- if in doubt read documentation
- [Kubernetes Documentation](https://kubernetes.io/docs/home/)
- [Minikube Documentation](https://minikube.sigs.k8s.io/docs/)
