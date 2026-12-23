---
title: "深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南"
description: "模板改写与迁移指南：围绕「电池充电项目vLLM 服务化与并发吞吐指南」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d11-model-selection/r04-005-vllm-serving.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南

「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」不假设读者已记住手册细节，因此把对象 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D11-deepen-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 工程锚点表：深化：电池充电项目vLLM…（D11-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D11-deepen-005 |
| 主题焦点 | 模板改写与迁移指南：围绕「电池充电项目vLLM 服务化与并发吞吐指南」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-005 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D11-deepen-005 · 记录 D11-deepen-005 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D11-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D11-deepen-005 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D11-deepen-005） · 记录 D11-deepen-005 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D11-deepen-005 |

## 核验事实列表（D11-deepen-005）

- **事实 1：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- **事实 2：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- **事实 3：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- **事实 4：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- **事实 5：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- **事实 7：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- **事实 8：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1624/4095、Vref 3300 mV 换算约 1308 mV；PWM 周期 2624 tick、占空比 122‰ 对应比较值 320（D11-deepen-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）

## 场景拆解与适用边界：深化：电池充电项目vLLM…（D11-deepen-005）

面对「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「模板改写与迁移指南：围绕「电池充电项目vLLM 服务化与并发吞吐指南」补充锂电池充电与保护…」展开。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。对 STM32G4 ADC/I2C / ESP32-S3 ADC /… 而言，特别要检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。

场景补充（vllm-serving-template）：对象为 STM32G4 ADC/I2C / ESP32-S3 ADC /…，当前核验版本与日期是 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-005） 记录（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。

## 交付要点（8 条）（D11-deepen-005）

1. **范围与完成定义。** 在「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」开始前固定范围：对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收以「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」为唯一完成定义，超出部分记录到后续清单。记录 D11-deepen-005 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D11-deepen-005）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的版本过滤；与模板改写与迁移指南：围绕「电池充电项目vLLM 服务化与并发吞吐指南」补充锂电池充电与保护… 无关的长日志先裁剪成带路径的索引。本页输入标识 vllm-serving-template，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；寄存器/配置项按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。核验口径 D11-deepen-005：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」时先把模板改写与迁移指南：围绕「电池充电项目vLLM 服务化与并发吞吐指南」补充锂电池充电与保护… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D11-deepen-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」的通过标准不是“能跑”，而是完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D11-deepen-005）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。反例记录（D11-deepen-005）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。边界记录（D11-deepen-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。复查安排（D11-deepen-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）。

### 模型容量测算与基准脚本（D11-deepen-005）

```bash
#  模型选型核验（D11-deepen-005）
# 1) 查看本机资源与已安装模型
nproc; free -h; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null || true
ollama list 2>/dev/null || true
# 2) 固定任务集与上下文长度，记录 TTFT、tokens/s、峰值内存
idf.py set-target esp32s3 && idf.py build
# 3) 预算口径：评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-005）
# 4) 核对模型 ID、版本日期与官方价格页，避免使用已弃用模型
```

| 选型维度 | 本地/云端核对项 | 估算口径 | 证据（D11-deepen-005） |
| --- | --- | --- | --- |
| 内存/显存 | 权重 + KV cache + 运行时开销 | 参数量×量化位宽/8 + cache | 记录 D11-deepen-005 |
| 延迟 | TTFT 与 tokens/s | 固定 10 个任务重复 3 次 | 均值/最大值 |
| 成本 | GPU 小时或每百万 token | 按任务总输入输出折算 | 记录 D11-deepen-005 |
| 降级 | 云端失败切本地或小模型 | 阈值与回退顺序 | 演练记录 |

## 风险矩阵：深化：电池充电项目vLLM…（D11-deepen-005）

| 检查维度 | 「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D11-deepen-005） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D11-deepen-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D11-deepen-005） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D11-deepen-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D11-deepen-005 |

## 易错点对照（D11-deepen-005）

1. **误区（D11-deepen-005）：** 在「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁…」中把「模板改写与迁移指南：围绕「电池充电项目vLLM 服务化与并发吞吐指南」补充…」当口号，没有写成可执行验收标准（D11-deepen-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D11-deepen-005）：** 处理「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁…」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D11-deepen-005）；**纠正：** 为 D11-deepen-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D11-deepen-005）：** 撰写「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D11-deepen-005）；**纠正：** 回到 D11-deepen-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D11-deepen-005）：** 推进「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁…」时放任范围扩张、密钥进入上下文或无关文件被改写（D11-deepen-005）；**纠正：** 对 D11-deepen-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D11-deepen-005）：** 交付「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D11-deepen-005）；**纠正：** 为 D11-deepen-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D11-deepen-005）

- [ ] 已写明「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」的范围、禁止项与完成定义（D11-deepen-005）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）

## 参考与互链（D11-deepen-005）

- 基础页：[r04-005-vllm-serving.md](r04-005-vllm-serving.md)
- 同模块关联：[r04-deepen-009-code-eval-taskset-version.md](r04-deepen-009-code-eval-taskset-version.md)
- 跨模块阅读 D14：[r04-001-fake-api.md](../d14-hallucination-verification/r04-001-fake-api.md)（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）

## 来源与核验日期（D11-deepen-005）

以下来源用于「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写…」口径核对（记录 D11-deepen-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-005）（补充：见「深化：电池充电项目vLLM 服务化与并发吞吐指南——模板改写与迁移指南」）

---

**上一篇**：[专题：llama.cpp 参数与离线推理（ADC 采样校准）——实测数据与验证记录](./r04-deepen-004-llamacpp-offline-measured-note.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CPU/GPU/内存容量估算：模拟前端实战——检查清单与验收门禁](./r04-deepen-006-cpu-gpu-memory-sizing-checklist.md)
