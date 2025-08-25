# KGRefiZor_experiment

The **KGRefiZor_experiment** directory contains the datasets, fine-tuning configurations, LoRA weight files, experimental results, and statistical scripts used in our experiments.  

## Datasets
Our experiments involve three datasets: [Harry Potter](./dataset/result_harry.json), [Software Architecture ](./dataset/result_sa.json), and [DocRED](./dataset/result_DocRED_train.json).  
We provide JSON-format versions of the Harry Potter and Software Architecture  and a train dataset of DocRED, while [the full version of DocRED](https://github.com/thunlp/DocRED.git) are linked to its official GitHub repository.  

## Fine-tuning Configuration
We fine-tuned the models using [LLaMAFactory](https://github.com/hiyouga/LLaMA-Factory/blob/main/README.md).  
The fine-tuning configuration on harry dataset is as follows:  
### LlaMA
```bash 
CUDA_VISIBLE_DEVICES=0 llamafactory-cli train \
--stage sft \
--do_train \
--model_name_or_path meta-llama/Llama-3.1-8B-Instruct  \
--dataset docred_llama3_format \
--dataset_dir ./data \
--output_dir ./saves/llama3_finetune_big \
--template llama3 \
--quantization_method bnb \
--finetuning_type lora \
--quantization_bit 4 \
--overwrite_cache \
--overwrite_output_dir \
--cutoff_len 3050 \
--preprocessing_num_workers 16 \
--per_device_train_batch_size 1 \
--per_device_eval_batch_size 1 \
--gradient_accumulation_steps 32 \
--lr_scheduler_type cosine \
--logging_steps 50 \
--warmup_steps 20 \
--save_steps 1000 \
--eval_steps 500 \
--learning_rate 5e-5 \
--num_train_epochs 5.0 \
--val_size 0.1 \
--plot_loss \
--fp16 \
--trust_remote_code True
```
### GLM
```bash
CUDA_VISIBLE_DEVICES=0 llamafactory-cli train \
--stage sft \
--do_train \
--model_name_or_path THUDM/glm-4-9b-chat  \
--dataset docred_llama3_format \
--dataset_dir ./data \
--output_dir  ./saves/glm4_finetune_big \
--template glm4 \
--quantization_method bnb \
--finetuning_type lora \
--quantization_bit 4 \
--overwrite_cache \
--overwrite_output_dir \
--cutoff_len 3050 \
--preprocessing_num_workers 16 \
--per_device_train_batch_size 1 \
--per_device_eval_batch_size 1 \
--gradient_accumulation_steps 32 \
--lr_scheduler_type cosine \
--logging_steps 50 \
--warmup_steps 20 \
--save_steps 1000 \
--eval_steps 500 \
--learning_rate 5e-5 \
--num_train_epochs 5.0 \
--val_size 0.1 \
--plot_loss \
--fp16 \
--trust_remote_code True
```

## LoRA Weights
We provide four sets of LoRA weights. Due to its large size, we have hosted it on [Google Cloud](https://drive.google.com/drive/folders/1P-5YiLArB6UlzbZDL07eY8ZR8m7YgFpg?usp=sharing). The explanation is provided below.

| LoRA Weights            | Description                       |
|--------------------------|-----------------------------------|
| [llama3_finetune_brief](https://drive.google.com/drive/folders/1TT9zYg2Sx26qHin3G5Nnz7siLiSa9aOt?usp=sharing)   | Fine-tuned LLaMA using the *brief* prompt |
| [llama3_finetune_detail](https://drive.google.com/drive/folders/19teJ6ssqNzSHE13V3xqTJzo9nCpI0i7e?usp=sharing) | Fine-tuned LLaMA using the *detailed* prompt |
| [glm4_finetune_brief](https://drive.google.com/drive/folders/1V8dNsTFULmUQLOh7ZkOyQpXcIMb-3yNB?usp=sharing)       | Fine-tuned GLM using the *brief* prompt |
| [glm4_finetune_detail](https://drive.google.com/drive/folders/111M7hNjQpjXgZ8tjf90A2Tx5E2jdN1O9?usp=sharing)     | Fine-tuned GLM using the *detailed* prompt |

The fine-tuned model can be utilized by executing the command below.

```bash 
CUDA_VISIBLE_DEVICES=0 llamafactory-cli webchat \
--model_name_or_path meta-llama/Llama-3.1-8B-Instruct \
--adapter_name_or_path ./saves/llama3_finetune_brief \
--template llama3 \
--finetuning_type lora
```
By modifying `adapter_name_or_path`, you can apply different LoRA weights.
Such as:

```bash
CUDA_VISIBLE_DEVICES=0 llamafactory-cli webchat \
--model_name_or_path meta-llama/Llama-3.1-8B-Instruct \
--adapter_name_or_path ./saves/llama3_finetune_detail  \
--template llama3 \
--finetuning_type lora
```

## Experimental Results and Statistical Scripts
We provide both the experimental results and the corresponding statistical scripts. The [result](./result/) contains outputs from the [Harry Potter](./result/result_harry/) and [Software Architecture ](./result/result_sa/) datasets. 

Both folders contain files that adhere to the same naming convention. The files are described as follows:  
| Scripts                                | Description                        |
|-----------------------------------------|------------------------------------|
| [sum_entities.py](./scripts/sum_entities.py)            | Entity statistical script         |
| [sum_relations.py](./scripts/sum_relations.py)           | Relation statistical script       |

| Result                                | Description                        |
|-----------------------------------------|------------------------------------|
| result_end.json            | Ground truth                        |
| result_glm_brief.json      | Results of GLM + *brief* prompt     |
| result_glm_detail.json     | Results of GLM + *detailed* prompt  |
| result_glm_ft_brief.json   | Results of fine-tuned GLM + *brief* prompt |
| result_glm_ft_detail.json  | Results of fine-tuned GLM + *detailed* prompt |
| result_gpt_self_corrected_subgraph.json | GPT with self-correction + subgraph |
| result_gpt_self_corrected.json | GPT with self-correction          |
| result_gpt.json            | GPT results                         |
| result_llama_brief.json    | Results of LLaMA + *brief* prompt   |
| result_llama_detail.json   | Results of LLaMA + *detailed* prompt|
| result_llama_ft_brief.json | Results of fine-tuned LLaMA + *brief* prompt |
| result_llama_ft_detail.json| Results of fine-tuned LLaMA + *detailed* prompt |
| result.json                | KGRefiZor results                   |