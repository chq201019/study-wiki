---
title: "深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单"
description: "团队落地与评审清单：围绕「编造命令与参数识别——面向ADC 采样校准的操作与验收」补充 ADC 采样与校准场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d14-hallucination-verification/r04-003-fake-command.md"
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单

这是一页可以照着执行的「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D14-deepen-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 工程锚点表：深化：编造命令与参数识别——面向AD…（D14-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D14-deepen-003 |
| 主题焦点 | 团队落地与评审清单：围绕「编造命令与参数识别——面向ADC 采样校准的操作与验收」补充 ADC 采样与校准场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-003 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D14-deepen-003 · 记录 D14-deepen-003 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D14-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D14-deepen-003 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D14-deepen-003） · 记录 D14-deepen-003 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D14-deepen-003 |

## 核验事实列表（D14-deepen-003）

- **事实 1：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- **事实 2：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- **事实 3：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- **事实 4：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- **事实 5：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- **事实 6：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- **事实 7：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- **事实 8：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 361/4095、Vref 3300 mV 换算约 290 mV；PWM 周期 1457 tick、占空比 552‰ 对应比较值 804（D14-deepen-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）

## 场景拆解与适用边界：深化：编造命令与参数识别——面向AD…（D14-deepen-003）

把「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。对 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 而言，特别要检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。

页面 D14-deepen-003 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 361/4095、Vref 3300 mV → 290 mV；周期 1457 tick、占空比 552‰ → 比较值 804；4657 mA 经 17 mΩ 检流 → 791 mV；输入 2757 token、输出 1057 token 按 0.30/1.20 美元每百万 token 估算 \$0.002096。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。

## 交付要点（8 条）（D14-deepen-003）

1. **范围与完成定义。** 在「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」开始前固定范围：对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收以「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」为唯一完成定义，超出部分记录到后续清单。记录 D14-deepen-003 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D14-deepen-003）。
2. **输入证据与上下文。** 为「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」准备证据索引时，先列 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节/日期与本地仓库路径，再把模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 fake-command-team，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…），再引用 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 与模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。核验口径 D14-deepen-003：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 落地「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D14-deepen-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」的通过标准不是“能跑”，而是输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D14-deepen-003）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。
6. **失败模式与纠偏。** 重点检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。反例记录（D14-deepen-003）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。边界记录（D14-deepen-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。复查安排（D14-deepen-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）。

### 事实核验记录与验证阶梯（D14-deepen-003）

```yaml
#  事实核验记录（D14-deepen-003）
claim: "团队落地与评审清单：围绕「编造命令与参数识别——面向ADC 采样校准的操作与验收」补充 ADC 采样与校准…"
sources:
  - name: "ESP-IDF ESP32-S3 ADC oneshot 文档"
    verified_at: "2026-12-16"
    version_section: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC…"
checks:
  - level: L1_compile
    action: "本地编译/静态检查"
    evidence: "退出码与告警摘要"
  - level: L2_test
    command: "idf.py set-target esp32s3 && idf.py build"
    expected: "输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…"
  - level: L3_host_model
    action: "主机模型/协议模拟验证"
    note: "未上板不得写成上板通过"
  - level: L4_board
    action: "目标板波形/寄存器读回"
    note: "高风险寄存器与电气项必须人工签字"
human_review: "待上板/待手册核对项单独列出"
```

| 核验阶梯 | 适用事实 | 证据 | 结论（D14-deepen-003） |
| --- | --- | --- | --- |
| L1 编译 | API/类型/签名 | 编译器退出码 | 记录 D14-deepen-003 |
| L2 测试 | 行为与边界 | 测试计数与日志 | 通过/驳回 |
| L3 主机模型 | 协议/状态机 | 可复现实验记录 | 不等于上板 |
| L4 上板 | 时序/电气/寄存器 | 波形与读回 | 需人工签字 |

## 风险矩阵：深化：编造命令与参数识别——面向AD…（D14-deepen-003）

| 检查维度 | 「深化：编造命令与参数识别——面向ADC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D14-deepen-003） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D14-deepen-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D14-deepen-003） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D14-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D14-deepen-003 |

## 常见误区（D14-deepen-003）

1. **误区（D14-deepen-003）：** 在「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——…」中把「团队落地与评审清单：围绕「编造命令与参数识别——面向ADC…」当口号，没有写成可执行验收标准（D14-deepen-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D14-deepen-003）：** 处理「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D14-deepen-003）；**纠正：** 为 D14-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D14-deepen-003）：** 撰写「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D14-deepen-003）；**纠正：** 回到 D14-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D14-deepen-003）：** 推进「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——…」时放任范围扩张、密钥进入上下文或无关文件被改写（D14-deepen-003）；**纠正：** 对 D14-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D14-deepen-003）：** 交付「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D14-deepen-003）；**纠正：** 为 D14-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D14-deepen-003）

- [ ] 已写明「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评…」的范围、禁止项与完成定义（D14-deepen-003）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）

## 参考与互链（D14-deepen-003）

- 基础页：[r04-003-fake-command.md](r04-003-fake-command.md)
- 同模块关联：[r04-deepen-012-fact-workflow-owner-evidence.md](r04-deepen-012-fact-workflow-owner-evidence.md)（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- 跨模块阅读 D17：[r04-001-adc-scale.md](../d17-case-studies/r04-001-adc-scale.md)（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）

## 来源与核验日期（D14-deepen-003）

以下来源用于「深化：编造命令与参数识别——面向ADC…」口径核对（记录 D14-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-003）（补充：见「深化：编造命令与参数识别——面向ADC 采样校准的操作与验收——团队落地与评审清单」）

---

**上一篇**：[过流/过温保护状态机场景下的编造寄存器地址与位域识别——跨工具对比](./r04-deepen-002-fake-register-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录](./r04-deepen-004-doc-cross-check-measured-note.md)
