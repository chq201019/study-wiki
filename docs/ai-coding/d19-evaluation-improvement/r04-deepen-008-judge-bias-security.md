---
title: "深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界"
description: "安全与权限边界：围绕「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」补充 ADC 采样与校准场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r04-008-judge-bias.md"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界

本页从工程落地角度拆解「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」，把「安全与权限边界：围绕「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」补充 ADC…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…。本页记录 D19-deepen-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页事实锚点：深化：LLM 评审偏差与校准——面向…（D19-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D19-deepen-008 |
| 主题焦点 | 安全与权限边界：围绕「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」补充 ADC 采样与校准场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-008 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D19-deepen-008 · 记录 D19-deepen-008 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D19-deepen-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-deepen-008 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D19-deepen-008） · 记录 D19-deepen-008 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-deepen-008 |

## 可核验事实清单（D19-deepen-008）

- **事实 1：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- **事实 2：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- **事实 3：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- **事实 4：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- **事实 5：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- **事实 6：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- **事实 7：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- **事实 8：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 14/4095、Vref 3300 mV 换算约 11 mV；PWM 周期 1014 tick、占空比 114‰ 对应比较值 116（D19-deepen-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）

## 场景拆解与适用边界：深化：LLM 评审偏差与校准——面向…（D19-deepen-008）

「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…、关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 与如何证明结果正确。

记录 D19-deepen-008 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-008）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（judge-bias-security）：对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…，当前核验版本与日期是 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-008） 记录（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）。

## 核心操作要点（D19-deepen-008）

1. **范围与完成定义。** 在「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」开始前固定范围：对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收以「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」为唯一完成定义，超出部分记录到后续清单。记录 D19-deepen-008 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D19-deepen-008）。
2. **输入证据与上下文。** 为「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」准备证据索引时，先列 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节/日期与本地仓库路径，再把模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 judge-bias-security，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D19-deepen-008：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 执行「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」时先把安全与权限边界：围绕「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」补充… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D19-deepen-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」的通过标准不是“能跑”，而是输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D19-deepen-008）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）。
6. **失败模式与纠偏。** 「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」的风险清单至少包含 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D19-deepen-008）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）。边界记录（D19-deepen-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）。复查安排（D19-deepen-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）。

### 评测样例与评分表（D19-deepen-008）

```yaml
#  评测任务样例（D19-deepen-008）
eval_id: 
task: "安全与权限边界：围绕「LLM 评审偏差与校准——面向ADC 采样校准的操作与验收」补充 ADC 采样与校准 场景的失败证据…"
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

| 评分维度 | 权重 | 评分依据 | 记录（D19-deepen-008） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-deepen-008 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-deepen-008 |

## 判定矩阵与证据：深化：LLM 评审偏差与校准——面向…（D19-deepen-008）

| 检查维度 | 「深化：LLM 评审偏差与校准——面向ADC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-deepen-008） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-deepen-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-deepen-008） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D19-deepen-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-deepen-008 |

## 反例与修正（D19-deepen-008）

1. **误区（D19-deepen-008）：** 在「深化：LLM 评审偏差与校准——面向ADC…」中把「安全与权限边界：围绕「LLM 评审偏差与校准——面向ADC…」当口号，没有写成可执行验收标准（D19-deepen-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D19-deepen-008）：** 处理「深化：LLM 评审偏差与校准——面向ADC…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D19-deepen-008）；**纠正：** 为 D19-deepen-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-deepen-008）：** 撰写「深化：LLM 评审偏差与校准——面向ADC…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D19-deepen-008）；**纠正：** 回到 D19-deepen-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-deepen-008）：** 推进「深化：LLM 评审偏差与校准——面向ADC…」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-deepen-008）；**纠正：** 对 D19-deepen-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-deepen-008）：** 交付「深化：LLM 评审偏差与校准——面向ADC…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-deepen-008）；**纠正：** 为 D19-deepen-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D19-deepen-008）

- [ ] 已写明「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权…」的范围、禁止项与完成定义（D19-deepen-008）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）

## 关联页面（D19-deepen-008）

- 基础页：[r04-008-judge-bias.md](r04-008-judge-bias.md)
- 同模块关联：[r04-deepen-009-cost-in-eval-version.md](r04-deepen-009-cost-in-eval-version.md)（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）

## 来源与核验日期（D19-deepen-008）

以下来源用于「深化：LLM 评审偏差与校准——面向ADC…」口径核对（记录 D19-deepen-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）（补充：见「深化：LLM 评审偏差与校准——面向ADC 采样校准的操作与验收——安全与权限边界」）

---

**上一篇**：[过流/过温保护状态机场景下的黄金数据集版本管理——成本与配额复盘](./r04-deepen-007-golden-version-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：成本调整后评测（电池充电）——版本升级与兼容性](./r04-deepen-009-cost-in-eval-version.md)
