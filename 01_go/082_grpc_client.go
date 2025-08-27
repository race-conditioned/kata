// go: connect grpc client, call remote method, print response

package main

import (
	"context"
	"log"
	"time"

	pb "example.com/demo" // replace with module path

	"google.golang.org/grpc"
)

func main() {
	conn, err := grpc.Dial("localhost:50051", grpc.WithInsecure())
	if err != nil {
		log.Fatal(err)
	}
	defer conn.Close()

	client := pb.NewGreeterClient(conn)

	ctx, cancel := context.WithTimeout(context.Background(), time.Second)
	defer cancel()

	resp, err := client.SayHello(ctx, &pb.HelloRequest{Name: "Alice"})
	if err != nil {
		log.Fatal(err)
	}
	log.Println("Response:", resp.Message)
}
