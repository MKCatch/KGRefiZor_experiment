# KGRefiZor_experiment

The **KGRefiZor_experiment** directory contains the datasets, fine-tuning configurations, LoRA weight files, experimental results, and statistical scripts used in our experiments.  

## Datasets
Our experiments are conducted on three datasets: [Harry Potter](./dataset/result_harry.json), [Software Architecture Practices](./dataset/result_sa.json), and [DocRED](./dataset/result_DocRED_train.json).  
We provide JSON-format versions of the Harry Potter and Software Architecture Practices and a train version of DocRED, while [other](https://github.com/thunlp/DocRED.git) are linked to its official GitHub repository.  

## Fine-tuning Configuration
We fine-tuned the models using [LLaMAFactory](https://github.com/hiyouga/LLaMA-Factory/blob/main/README_zh.md).  
The fine-tuning configuration is as follows:  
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

## LoRA Weights
We provide four sets of LoRA weights. Due to its large size, we have hosted it on [Google Cloud](). The explanation is provided below.

| LoRA Weights            | Description                       |
|--------------------------|-----------------------------------|
| [llama3_finetune_brief]()   | Fine-tuned LLaMA using the *brief* prompt |
| [llama3_finetune_detail]() | Fine-tuned LLaMA using the *detailed* prompt |
| [glm4_finetune_brief]()       | Fine-tuned GLM using the *brief* prompt |
| [glm4_finetune_detail]()     | Fine-tuned GLM using the *detailed* prompt |

By applying these LoRA weights, one can reproduce our fine-tuned models.  

## Experimental Results and Statistical Scripts
We provide both the experimental results and the corresponding statistical scripts. The [result](./result/) contains outputs from the [Harry Potter](./result/result_harry/) and [Software Architecture Practices](./result/result_sa/) datasets. 

The files are described as follows:  

| Filename                                | Description                        |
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
| sum_entities.py            | Entity summarization script         |
| sum_relations.py           | Relation summarization script       |
