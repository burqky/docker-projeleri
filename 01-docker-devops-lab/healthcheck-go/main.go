package main

import (
	"fmt"
	"net/http"
)

func main() {
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintln(w, "Go Multi-Stage Servisi Aktif!")
	})
	http.ListenAndServe(":8081", nil)
}
