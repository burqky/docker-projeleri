FROM golang:1.21 AS builder
WORKDIR /app
COPY go.mod main.go ./
RUN CGO_ENABLED=0 GOOS=linux go build -o myapp main.go

FROM alpine:latest
WORKDIR /app
COPY --from=builder /app/myapp .
EXPOSE 8081
CMD ["./myapp"]
