---
title: "CPU/GPU/内存容量估算：模拟前端 R04 实战"
description: "按参数量、量化位宽与上下文估算显存与内存；结合 运放/电桥模拟前端（STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r04", "本地与云端模型选型", "新写", "analog-frontend"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# CPU/GPU/内存容量估算：模拟前端 R04 实战

面对「CPU/GPU/内存容量估算：模拟前端 R04 实战」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「按参数量、量化位宽与上下文估算显存与内存；结合 运放/电桥模拟前端（STM32G4 OPAMP+ADC…」展开。 本页记录 D11-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…」，核验日期 2026-12-16。

## 本页信息卡：CPU/GPU/内存容量估算…（D11-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC（运放/电桥模拟前端） · 记录 D11-new-006 |
| 主题焦点 | 按参数量、量化位宽与上下文估算显存与内存；结合 运放/电桥模拟前端（STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D11-new-006 |
| 关键参数/锚点 | 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益 100×，共模落在 ADC 输入范围，采样率 1…；记录 D11-new-006 · 记录 D11-new-006 |
| 寄存器/事实/环境 | STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节 · 记录 D11-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D11-new-006 |
| 验收指标 | 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数；证据可追溯到需求编号与官方手册章节（D11-new-006） · 记录 D11-new-006 |
| 适用版本/核验日期 | STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节；核验日期 2026-12-16（D11-new-006）；核验日期：2026-12-16 · 记录 D11-new-006 |

## 可核验事实清单（10 项）（D11-new-006）

- **事实 1：** 源阻抗与 ADC 采样保持时间匹配，必要时加缓冲运放降低驱动阻抗（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- **事实 3：** STM32G4 内置 OPAMP 可通过 OPAMP_CSR 配置同相/反相/跟随/ PGA 模式并连接内部 ADC 通道（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- **事实 4：** STM32G4 ADC 参考电压与 VDDA 共节点时，测量精度受 VDDA 噪声与漂移影响（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- **事实 5：** ESP32-S3 ADC oneshot 文档提供衰减档位与校准，适合电桥放大后的单端信号采样（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- **事实 6：** RP2040 ADC 输入范围 0–3.3 V 左右，超范围需外部衰减或限幅保护（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- **事实 7：** 电桥激励 3.3 V、增益 100× 时满量程差分输入约 33 mV（按 3.3 V 输出摆幅计算）（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- **事实 8：** RC 抗混叠截止频率可按采样率/10 取 100 Hz（采样 1 kSPS 场景）（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1708/4095、Vref 3300 mV 换算约 1376 mV；PWM 周期 2708 tick、占空比 206‰ 对应比较值 558（D11-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）

## 场景拆解与适用边界：CPU/GPU/内存容量估算…（D11-new-006）

「CPU/GPU/内存容量估算：模拟前端 R04 实战」的讨论对象是 STM32G4 OPAMP+ADC / ESP32-S3 ADC /…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

若要把本页 cpu-gpu-memory-sizing 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（D11-new-006）。

场景补充（cpu-gpu-memory-sizing）：对象为 STM32G4 OPAMP+ADC / ESP32-S3 ADC /…，当前核验版本与日期是 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D11-new-006） 记录（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）。

## 关键结论与口径（D11-new-006）

1. **范围与完成定义。** 面向「CPU/GPU/内存容量估算：模拟前端 R04 实战」，先签任务卡再动手：完成条件为 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…，禁止修改与 运放/电桥模拟前端 的规格、实现、测试与验收证据（D11-new-006） 无关的文件、配置与依赖。 记录 D11-new-006 的对象为 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040…，范围为 运放/电桥模拟前端 的规格、实现、测试与验收证据（D11-new-006）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）。 本页输入标识 cpu-gpu-memory-sizing，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「CPU/GPU/内存容量估算：模拟前端 R04 实战」涉及的核心事实包括 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益… 与 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D11-new-006：参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；手册依据 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 按参数量、量化位宽与上下文估算显存与内存；结合 运放/电桥模拟前端（STM32G4… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D11-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「CPU/GPU/内存容量估算：模拟前端 R04 实战」的验收把 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端）。 通过标准（D11-new-006）：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）。
6. **失败模式与纠偏。** 重点检查 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）。 反例记录（D11-new-006）：输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）。 边界记录（D11-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）。
8. **归档复查与迁移。** 把 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）。 复查安排（D11-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）。

### 模型容量测算与基准脚本（D11-new-006）

```bash
# R04 模型选型核验（D11-new-006）
# 1) 查看本机资源与已安装模型
nproc; free -h; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null || true
ollama list 2>/dev/null || true
# 2) 固定任务集与上下文长度，记录 TTFT、tokens/s、峰值内存
idf.py set-target esp32s3 && idf.py build
# 3) 预算口径：评审工时、回归测试时间与代理上下文 token 预算（D11-new-006）
# 4) 核对模型 ID、版本日期与官方价格页，避免使用已弃用模型
```

| 选型维度 | 本地/云端核对项 | 估算口径 | 证据（D11-new-006） |
| --- | --- | --- | --- |
| 内存/显存 | 权重 + KV cache + 运行时开销 | 参数量×量化位宽/8 + cache | 记录 D11-new-006 |
| 延迟 | TTFT 与 tokens/s | 固定 10 个任务重复 3 次 | 均值/最大值 |
| 成本 | GPU 小时或每百万 token | 按任务总输入输出折算 | 记录 D11-new-006 |
| 降级 | 云端失败切本地或小模型 | 阈值与回退顺序 | 演练记录 |

## 检查维度对照：CPU/GPU/内存容量估算…（D11-new-006）

| 检查维度 | 「CPU/GPU/内存容量估算：模拟前端 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D11-new-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D11-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D11-new-006） |
| 风险样例 | 是否覆盖 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 | 反例、日志或测试用例 | 记录 D11-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D11-new-006 |

## 常见误区（D11-new-006）

1. **误区（D11-new-006）：** 在「CPU/GPU/内存容量估算：模拟前端 R04 实战」中把「按参数量、量化位宽与上下文估算显存与内存；结合 运放/电桥模拟前端…」当口号，没有写成可执行验收标准（D11-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…，留档输出与未覆盖边界。
2. **误区（D11-new-006）：** 处理「CPU/GPU/内存容量估算：模拟前端 R04 实战」时忽略 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 的触发条件，只按顺利路径测试（D11-new-006）；**纠正：** 为 D11-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D11-new-006）：** 撰写「CPU/GPU/内存容量估算：模拟前端 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D11-new-006）；**纠正：** 回到 D11-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D11-new-006）：** 推进「CPU/GPU/内存容量估算：模拟前端 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D11-new-006）；**纠正：** 对 D11-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D11-new-006）：** 交付「CPU/GPU/内存容量估算：模拟前端 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D11-new-006）；**纠正：** 为 D11-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D11-new-006）

- [ ] 已写明「CPU/GPU/内存容量估算：模拟前端 R04 实战」的范围、禁止项与完成定义（D11-new-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- [ ] 已确认关键参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…… 与 STM32G4 OPAMP+ADC / ESP32-S3… 实际版本一致（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- [ ] 已为 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 准备失败注入或反例检查（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）

## 深化与延伸（D11-new-006）

- R04 配套深化页：[r04-deepen-006-cpu-gpu-memory-sizing-checklist.md](r04-deepen-006-cpu-gpu-memory-sizing-checklist.md)
- 同模块关联：[r04-009-code-eval-taskset.md](r04-009-code-eval-taskset.md)（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- 跨模块阅读 D14：[r04-001-fake-api.md](../d14-hallucination-verification/r04-001-fake-api.md)（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）

## 来源与核验日期（D11-new-006）

以下来源用于「CPU/GPU/内存容量估算：模拟前端 R04 实战」口径核对（记录 D11-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）（补充：见「CPU/GPU/内存容量估算：模拟前端 R04 实战」）
