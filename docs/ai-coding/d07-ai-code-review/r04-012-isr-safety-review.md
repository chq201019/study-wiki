---
title: "ADC 采样与校准场景下的中断上下文安全审查"
description: "检查 ISR 内超时、日志、浮点/除零与共享状态竞争；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SPDX 许可证列表 · https://spdx.org/licenses/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC 采样与校准场景下的中断上下文安全审查

本页从工程落地角度拆解「ADC 采样与校准场景下的中断上下文安全审查」，把「检查 ISR 内超时、日志、浮点/除零与共享状态竞争；结合 ADC 采样与校准（ESP32-S3…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…。本页记录 D07-new-012：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 工程锚点表：ADC 采样与校准场景下的中断上下文…（D07-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D07-new-012 |
| 主题焦点 | 检查 ISR 内超时、日志、浮点/除零与共享状态竞争；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D07-new-012 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D07-new-012 · 记录 D07-new-012 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D07-new-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D07-new-012 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D07-new-012） · 记录 D07-new-012 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D07-new-012 |

## 核验事实列表（D07-new-012）

- **事实 1：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- **事实 2：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- **事实 3：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- **事实 4：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- **事实 5：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- **事实 6：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- **事实 7：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- **事实 8：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 35/4095、Vref 3300 mV 换算约 28 mV；PWM 周期 1227 tick、占空比 317‰ 对应比较值 389（D07-new-012）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）

## 场景拆解与适用边界：ADC 采样与校准场景下的中断上下文…（D07-new-012）

把「ADC 采样与校准场景下的中断上下文安全审查」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

记录 D07-new-012 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D07-new-012）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

对 isr-safety-review 的后续维护：关注 ESP-IDF ESP32-S3 ADC oneshot 文档的版本更新与条款变化，定期检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D07-new-012）。

## 交付要点（8 条）（D07-new-012）

1. **范围与完成定义。** 面向「ADC 采样与校准场景下的中断上下文安全审查」，先签任务卡再动手：完成条件为输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…，禁止修改与 ADC 采样与校准的规格、实现、测试与验收证据（D07-new-012） 无关的文件、配置与依赖。记录 D07-new-012 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D07-new-012）。
2. **输入证据与上下文。** 把 ESP-IDF ESP32-S3 ADC oneshot 文档的官方章节与本地命令输出放在同一证据目录，按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040… 的版本过滤；与检查 ISR 内超时、日志、浮点/除零与共享状态竞争；结合 ADC 采样与校准… 无关的长日志先裁剪成带路径的索引。本页输入标识 isr-safety-review，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「ADC 采样与校准场景下的中断上下文安全审查」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D07-new-012：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）。步骤记录 D07-new-012：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「ADC 采样与校准场景下的中断上下文安全审查」的通过标准不是“能跑”，而是输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D07-new-012）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）。反例记录（D07-new-012）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）。边界记录（D07-new-012）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA… 未退化后再切换并保留回滚路径（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）。复查安排（D07-new-012）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）。

### 审查证据与严重度判定（D07-new-012）

```diff
#  审查关注样例（D07-new-012）
-  return status;  # 反例：忽略错误码、单位与边界
+  if (status != 0) { log_err(status, "D07-new-012"); return status; }
+  if (!buf || len > MAX_LEN) return E_INVALID_ARG;
+  /* 证据：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…；审查员：@firmware-owner */
```

| 严重度 | 判定条件 | 处置 | 证据（D07-new-012） |
| --- | --- | --- | --- |
| 阻断 | VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 | 修复并补回归用例 | 命令输出+diff |
| 重要 | 边界/错误码/单位不一致 | 复核并记录结论 | 记录 D07-new-012 |
| 建议 | 可读性与命名 | 不阻断合并 | 评审意见 |
| 误报 | 无法复现或无证据 | 标注理由关闭 | 记录 D07-new-012 |

## 风险矩阵：ADC 采样与校准场景下的中断上下文…（D07-new-012）

| 检查维度 | 「ADC 采样与校准场景下的中断上下文安全审查」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D07-new-012） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D07-new-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D07-new-012） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D07-new-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D07-new-012 |

## 易错点对照（D07-new-012）

1. **误区（D07-new-012）：** 在「ADC 采样与校准场景下的中断上下文安全审查」中把「检查 ISR 内超时、日志、浮点/除零与共享状态竞争；结合 ADC…」当口号，没有写成可执行验收标准（D07-new-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D07-new-012）：** 处理「ADC 采样与校准场景下的中断上下文安全审查」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D07-new-012）；**纠正：** 为 D07-new-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D07-new-012）：** 撰写「ADC 采样与校准场景下的中断上下文安全审查」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D07-new-012）；**纠正：** 回到 D07-new-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D07-new-012）：** 推进「ADC 采样与校准场景下的中断上下文安全审查」时放任范围扩张、密钥进入上下文或无关文件被改写（D07-new-012）；**纠正：** 对 D07-new-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D07-new-012）：** 交付「ADC 采样与校准场景下的中断上下文安全审查」时只记录成功结果，不保存失败尝试、耗时与成本口径（D07-new-012）；**纠正：** 为 D07-new-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D07-new-012）

- [ ] 已写明「ADC 采样与校准场景下的中断上下文安全审查」的范围、禁止项与完成定义（D07-new-012）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）

## 参考与互链（D07-new-012）

- 同模块关联：[r04-002-boundary-semantic-review.md](r04-002-boundary-semantic-review.md)（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- 跨模块阅读 D10：[r04-001-chunking-code-fence.md](../d10-knowledge-rag/r04-001-chunking-code-fence.md)（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）

## 来源与核验日期（D07-new-012）

以下来源用于「ADC 采样与校准场景下的中断上下文安全审查」口径核对（记录 D07-new-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）（补充：见「ADC 采样与校准场景下的中断上下文安全审查」）

---

**上一篇**：[电源状态机与低功耗审查：电源保护实战](./r04-011-power-state-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[定点溢出与舍入审查——面向电池充电的操作与验收](./r04-013-fixedpoint-overflow-review.md)
