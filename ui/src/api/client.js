import axios from 'axios';

const client = axios.create({
  baseURL: 'http://localhost:7731/api',
});

export default client;
