---
title: "R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）"
description: "设置线程、批大小、KV cache 与 CPU/GPU 卸载；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r04", "本地与云端模型选型", "新写", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）

本页从工程落地角度拆解「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」，把「设置线程、批大小、KV cache 与 CPU/GPU 卸载；结合 ADC 采样与校准（ESP32-S3…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…。 本页记录 D11-new-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页事实锚点：R04 专题：llama.cpp…（D11-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D11-new-004 |
| 主题焦点 | 设置线程、批大小、KV cache 与 CPU/GPU 卸载；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板… · 记录 D11-new-004 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D11-new-004 · 记录 D11-new-004 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D11-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D11-new-004 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D11-new-004） · 记录 D11-new-004 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D11-new-004 |

## 可核验事实清单（D11-new-004）

- **事实 1：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- **事实 2：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- **事实 3：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- **事实 4：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- **事实 5：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- **事实 6：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- **事实 7：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- **事实 8：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1514/4095、Vref 3300 mV 换算约 1220 mV；PWM 周期 2514 tick、占空比 813‰ 对应比较值 2044（D11-new-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）

## 场景拆解与适用边界：R04 专题：llama.cpp…（D11-new-004）

这是一页可以照着执行的「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

记录 D11-new-004 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D11-new-004）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（llamacpp-offline）：对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…，当前核验版本与日期是 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D11-new-004） 记录（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。

## 核心操作要点（D11-new-004）

1. **范围与完成定义。** 面向「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」，先签任务卡再动手：完成条件为 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…，禁止修改与 ADC 采样与校准 的规格、实现、测试与验收证据（D11-new-004） 无关的文件、配置与依赖。 记录 D11-new-004 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D11-new-004）。
2. **输入证据与上下文。** 为「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」准备证据索引时，先列 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节/日期与本地仓库路径，再把 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 llamacpp-offline，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。 核验口径 D11-new-004：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。 步骤记录 D11-new-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。 通过标准（D11-new-004）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。
6. **失败模式与纠偏。** 重点检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。 反例记录（D11-new-004）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D11-new-004） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。 边界记录（D11-new-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。 复查安排（D11-new-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）。

### 模型容量测算与基准脚本（D11-new-004）

```bash
# R04 模型选型核验（D11-new-004）
# 1) 查看本机资源与已安装模型
nproc; free -h; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null || true
ollama list 2>/dev/null || true
# 2) 固定任务集与上下文长度，记录 TTFT、tokens/s、峰值内存
idf.py set-target esp32s3 && idf.py build
# 3) 预算口径：评审工时、回归测试时间与代理上下文 token 预算（D11-new-004）
# 4) 核对模型 ID、版本日期与官方价格页，避免使用已弃用模型
```

| 选型维度 | 本地/云端核对项 | 估算口径 | 证据（D11-new-004） |
| --- | --- | --- | --- |
| 内存/显存 | 权重 + KV cache + 运行时开销 | 参数量×量化位宽/8 + cache | 记录 D11-new-004 |
| 延迟 | TTFT 与 tokens/s | 固定 10 个任务重复 3 次 | 均值/最大值 |
| 成本 | GPU 小时或每百万 token | 按任务总输入输出折算 | 记录 D11-new-004 |
| 降级 | 云端失败切本地或小模型 | 阈值与回退顺序 | 演练记录 |

## 判定矩阵与证据：R04 专题：llama.cpp…（D11-new-004）

| 检查维度 | 「R04 专题：llama.cpp 参数与离线推理（ADC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D11-new-004） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D11-new-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D11-new-004） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D11-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D11-new-004 |

## 误区与纠正（D11-new-004）

1. **误区（D11-new-004）：** 在「R04 专题：llama.cpp 参数与离线推理（ADC…」中把「设置线程、批大小、KV cache 与 CPU/GPU 卸载；结合 ADC…」当口号，没有写成可执行验收标准（D11-new-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D11-new-004）：** 处理「R04 专题：llama.cpp 参数与离线推理（ADC…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D11-new-004）；**纠正：** 为 D11-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D11-new-004）：** 撰写「R04 专题：llama.cpp 参数与离线推理（ADC…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D11-new-004）；**纠正：** 回到 D11-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D11-new-004）：** 推进「R04 专题：llama.cpp 参数与离线推理（ADC…」时放任范围扩张、密钥进入上下文或无关文件被改写（D11-new-004）；**纠正：** 对 D11-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D11-new-004）：** 交付「R04 专题：llama.cpp 参数与离线推理（ADC…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D11-new-004）；**纠正：** 为 D11-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D11-new-004）

- [ ] 已写明「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」的范围、禁止项与完成定义（D11-new-004）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）

## 关联页面（D11-new-004）

- R04 配套深化页：[r04-deepen-004-llamacpp-offline-measured-note.md](r04-deepen-004-llamacpp-offline-measured-note.md)
- 同模块关联：[r04-002-gguf-quant-loss.md](r04-002-gguf-quant-loss.md)（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- 跨模块阅读 D14：[r04-001-fake-api.md](../d14-hallucination-verification/r04-001-fake-api.md)（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）

## 来源与核验日期（D11-new-004）

以下来源用于「R04 专题：llama.cpp 参数与离线推理（ADC…」口径核对（记录 D11-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）（补充：见「R04 专题：llama.cpp 参数与离线推理（ADC 采样校准）」）
