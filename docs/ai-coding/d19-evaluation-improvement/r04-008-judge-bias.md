---
title: "LLM 评审偏差与校准——面向ADC 采样校准的操作与验收"
description: "检查位置偏差、长度偏差并与人工评分对齐；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LLM 评审偏差与校准——面向ADC 采样校准的操作与验收

围绕「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「检查位置偏差、长度偏差并与人工评分对齐；结合 ADC 采样与校准（ESP32-S3 ADC1 /…」。本页记录 D19-new-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 输入与约束锚点：LLM 评审偏差与校准——面向ADC…（D19-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D19-new-008 |
| 主题焦点 | 检查位置偏差、长度偏差并与人工评分对齐；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D19-new-008 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D19-new-008 · 记录 D19-new-008 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D19-new-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-new-008 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D19-new-008） · 记录 D19-new-008 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-new-008 |

## 事实与参数记录（D19-new-008）

- **事实 1：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- **事实 2：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- **事实 3：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- **事实 4：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- **事实 5：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- **事实 6：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- **事实 7：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- **事实 8：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1/4095、Vref 3300 mV 换算约 0 mV；PWM 周期 1001 tick、占空比 101‰ 对应比较值 101（D19-new-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）

## 场景拆解与适用边界：LLM 评审偏差与校准——面向ADC…（D19-new-008）

「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…、关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 与如何证明结果正确。

本页 judge-bias 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及检查位置偏差、长度偏差并与人工评分对齐；结合 ADC 采样与校准（ESP32-S3 ADC1… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 ADC oneshot 文档核对并标注验证方式（D19-new-008）。

页面 D19-new-008 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1/4095、Vref 3300 mV → 0 mV；周期 1001 tick、占空比 101‰ → 比较值 101；201 mA 经 11 mΩ 检流 → 22 mV；输入 901 token、输出 201 token 按 0.30/1.20 美元每百万 token 估算 \$0.000512。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）。

## 操作要点（8 条）（D19-new-008）

1. **范围与完成定义。** 把「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D19-new-008 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D19-new-008）。
2. **输入证据与上下文。** 上下文从 ESP-IDF ESP32-S3 ADC oneshot 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与检查位置偏差、长度偏差并与人工评分对齐；结合 ADC 采样与校准（ESP32-S3 ADC1… 直接相关的行号窗口。本页输入标识 judge-bias，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 核对复位值与写后读回（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）。核验口径 D19-new-008：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）。步骤记录 D19-new-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」的验收把输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。通过标准（D19-new-008）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）。
6. **失败模式与纠偏。** 「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」的风险清单至少包含 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D19-new-008）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）。边界记录（D19-new-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）。复查安排（D19-new-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）。

### 评测样例与评分表（D19-new-008）

```yaml
#  评测任务样例（D19-new-008）
eval_id: 
task: "检查位置偏差、长度偏差并与人工评分对齐；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…"
dataset_split: "private_holdout_v1"
scoring:
  auto_assertions:
    - name: build_passes
      command: "idf.py set-target esp32s3 && idf.py build"
      weight: 0.3
    - name: evidence_complete
      check: "diff + command_output + sources verified_at"
      weight: 0.2
  human_rubric:
    - "VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-new-008） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-new-008 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-new-008 |

## 记录与判定表：LLM 评审偏差与校准——面向ADC…（D19-new-008）

| 检查维度 | 「LLM 评审偏差与校准——面向ADC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-new-008） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-new-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-new-008） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D19-new-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-new-008 |

## 失败样例（D19-new-008）

1. **误区（D19-new-008）：** 在「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」中把「检查位置偏差、长度偏差并与人工评分对齐；结合 ADC 采样与校准…」当口号，没有写成可执行验收标准（D19-new-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D19-new-008）：** 处理「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D19-new-008）；**纠正：** 为 D19-new-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-new-008）：** 撰写「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D19-new-008）；**纠正：** 回到 D19-new-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-new-008）：** 推进「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-new-008）；**纠正：** 对 D19-new-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-new-008）：** 交付「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-new-008）；**纠正：** 为 D19-new-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D19-new-008）

- [ ] 已写明「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」的范围、禁止项与完成定义（D19-new-008）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）

## 相关条目（D19-new-008）

- 配套深化页：[r04-deepen-008-judge-bias-security.md](r04-deepen-008-judge-bias-security.md)
- 同模块关联：[r04-002-auto-human-score.md](r04-002-auto-human-score.md)（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）

## 来源与核验日期（D19-new-008）

以下来源用于「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」口径核对（记录 D19-new-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）（补充：见「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」）

---

**上一篇**：[过流/过温保护状态机场景下的黄金数据集版本管理](./r04-007-golden-version.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：成本调整后评测（电池充电）](./r04-009-cost-in-eval.md)
