--
-- PostgreSQL database dump
--

\restrict Wxs0oisUwpAXJbkIxNNk5SbgFDujWGp3mWnojvht4Lc1TTSwt79QOMVFvRPOSiq

-- Dumped from database version 17.6
-- Dumped by pg_dump version 17.6

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: conteudos; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.conteudos (
    nome character varying(150) NOT NULL,
    duracao_min integer NOT NULL,
    nota numeric(2,1) NOT NULL,
    CONSTRAINT conteudos_duracao_min_check CHECK ((duracao_min > 0)),
    CONSTRAINT conteudos_nota_check CHECK (((nota >= (0)::numeric) AND (nota <= (5)::numeric)))
);


--
-- Data for Name: conteudos; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.conteudos (nome, duracao_min, nota) FROM stdin;
Breaking Bad	47	4.9
Stranger Things	51	4.7
The Crown	58	4.5
Dark	53	4.6
The Mandalorian	42	4.1
The Boys	62	4.5
Peaky Blinders	57	4.8
Round 6	54	4.2
Narcos	52	4.6
Ozark	56	4.4
Succession	60	4.7
The Last of Us	53	4.8
The Witcher	60	4.2
Wednesday	52	4.3
Black Mirror	61	4.6
\.


--
-- Name: conteudos conteudos_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.conteudos
    ADD CONSTRAINT conteudos_pkey PRIMARY KEY (nome);


--
-- PostgreSQL database dump complete
--

\unrestrict Wxs0oisUwpAXJbkIxNNk5SbgFDujWGp3mWnojvht4Lc1TTSwt79QOMVFvRPOSiq

