# AM-P06｜运行与阻塞日志

> 当前为计划记录；没有下载模型、安装节点、执行 GPU 命令或运行 ComfyUI workflow。不得从本模板或预期答案推出实际结果。

## 当前状态

- Project status: design package; experiment `not-run`.
- 电脑和 GPU：用户曾提供 Windows + RTX 4060 8GB 背景；精确本机 SKU/显存/驱动未核实。
- ComfyUI/Python/PyTorch/runtime/node versions: 未采集。
- 模型和资产许可：未选定、未下载、未审查具体模型。
- ComfyUI workflow: 静态契约；没有 UI JSON、API JSON 或导入结果。
- 输入和输出媒体：只有合成文本；无图像输入文件、无模型生成输出文件。
- GPU/VRAM/耗时/质量：全部空白，未测。
- 云端/外部 API/NAS/企业/SAP：未连接；没有费用。

## 未执行检查

### 硬件、驱动和软件版本清点

- State: `not-run`
- Date/time: 未运行
- Actual values: none
- Method / evidence: `inventory/environment-capture.csv` 是空白模板
- Notes: 先用只读方式核对；不更新或安装软件

### 模型许可与节点供应链

- State: `not-run`
- Model/node selected: none
- Actual license review: none
- Evidence: `inventory/model-license-register.csv` 全空/未下载
- Notes: 任一许可不清或 node source untrusted 即 `blocked`

### 本地推理、GPU 和图像质量

- State: `not-run`
- Workflow: static contract only
- Output: none
- GPU/latency/quality result: none
- Evidence: `evidence/gpu-quality-metrics.csv` 空白
- Notes: 计划 512×512、batch=1 不是兼容性或性能测量

## 未来单次运行记录模板

```text
run_id:
date_time_timezone:
operator:
Windows_build:
GPU_exact_model_and_VRAM:
driver_version:
CUDA/runtime_version_and_source:
Python_PyTorch_versions:
ComfyUI_install_type_and_exact_ref:
node_class_list_version_and_source:
model_asset_revisions_hashes_and_license_refs:
workflow_format_and_hash:
prompt_fixture_ref_and_hash:
seed_resolution_batch_and_sampler_settings:
initial_GPU_load_and_memory:
peak_GPU_memory_measurement_tool_frequency:
start_end_timestamp_total_duration_sampling_duration:
output_format_dimensions_hash_and_personal_scratch_ref:
human_quality_rubric_scores_reviewer_date:
errors_OOM_or_thermal_conditions:
cleanup_and_application_stop_evidence:
external_network_cloud_NAS_company_SAP_used: no (verify)
status: not-run
limitations:
```

填写实际证据后才更新单项状态。若受驱动、许可或硬件条件阻塞，记录缺少的确切条件，不以模型大小推断显存结论。

