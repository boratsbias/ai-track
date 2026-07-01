---
title: AWS SageMaker
layout: default
---

# AWS SageMaker

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/) · **AWS SageMaker**

---

## Overview

AWS SageMaker provides enterprise-grade infrastructure for LLM fine-tuning and deployment with managed training jobs, model registry, endpoint deployment, and integration with AWS security and compliance services.

SageMaker JumpStart offers pre-built fine-tuning scripts for Llama, Mistral, and Flan-T5 with LoRA and full fine-tuning options. Training jobs run on p4d/p5 instances with automatic checkpointing to S3 and experiment tracking.

SageMaker is the choice for enterprises requiring VPC isolation, IAM access control, audit logging, and integration with existing AWS data pipelines.

## Key Concepts

- **JumpStart** - pre-built fine-tuning scripts for popular LLM architectures
- **Managed training** - submit job, SageMaker handles infrastructure provisioning
- **S3 integration** - datasets and checkpoints stored in S3 buckets
- **Model registry** - version and approve models before endpoint deployment
- **Endpoint deployment** - auto-scaling inference endpoints with A/B testing
- **VPC isolation** - run training and inference in private network environments
- **Compliance** - SOC2, HIPAA, FedRAMP certifications for regulated industries
- **Cost** - p4d.24xlarge (~$32/hr); use Spot instances for 70% cost reduction

