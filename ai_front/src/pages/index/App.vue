<script setup>
import { ref } from 'vue';
import { axiosInstance } from './main';
const question = ref("你好，你可以做什么?")
const stream = ref(true)
const content = ref("")
const askLLM = async () => {
	let res = await fetch("http://127.0.0.1:8000/stream/?question=" + question.value 
	+ "&username=user", {
		method: "GET",
		mode: "cors"
	})
	let data = await res.json()
	console.log(data)
}
	
	
</script>

<template>
	<div class="container">
	<div>
	<label>输入：</label>
	<input v-model="question" />
	<button @click="askLLM">提交</button>
	</div>
	<div class="output">
	<label>Streaming</label>
	<input type="checkbox" v-model="stream"/>
	<div>{{ content }}</div>
	</div>
	</div>
</template>

<style scoped></style>
