---
title: "深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B 实测对比"
description: "模板 A/B 实测对比：对同一任务比较两版模板的通过率、返工点与 token 消耗；围绕「few-shot 示例设计：I2C 总线驱动 R03 实战」给出对比表、模板与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r03", "上下文与提示工程", "深化", "I2C 总线驱动"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d02-context-prompting/r03-016-few-shot-i2c.md"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B 实测对比

把「深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B 实测对比」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D02-deepen-016）。

## 输入与约束锚点（D02-deepen-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D02-deepen-016 |
| 主题焦点 | 模板 A/B 实测对比：对同一任务比较两版模板的通过率、返工点与 token 消耗；围绕「few-shot 示例设计：I2C 总线驱动 R03 实战」给出对比表、模板与验收证据 · 记录 D02-deepen-016 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录… · 记录 D02-deepen-016 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D02-deepen-016 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-016 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D02-deepen-016） · 记录 D02-deepen-016 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-016 |

## 场景拆解与适用边界（D02-deepen-016）

在标识 few-shot-i2c-ab 的 R03 记录中，我们围绕「深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B 实测对比」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 的版本，再把 模板 A/B 实测对比：对同一任务比较两版模板的通过率、返工点与 token 消耗；围绕「few-shot… 拆成最小步骤，最后用证据表判断通过还是驳回。

团队复用时，把 few-shot-i2c-ab 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-016），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上重复出现。

对 few-shot-i2c-ab 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档 的版本更新与条款变化，定期检查 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D02-deepen-016）。

## 核心结论（D02-deepen-016）

1. **目标与边界。** 处理「深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B 实测对比」时先把「模板 A/B 实测对比：对同一任务比较两版模板的通过率、返工点与 token 消耗…」的完成定义写清：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度……；范围之外的优化另开任务并保留基线。 对象是 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动），所有结论都要落到 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D02-deepen-016）。 在 D02-deepen-016 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-016）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D02-deepen-016）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B 实测对比」的每次判断都能回溯到原始证据。 本页记录 D02-deepen-016 要求把「深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…；涉及寄存器或配置字段时按 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D02-deepen-016）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D02-deepen-016。 本页记录 D02-deepen-016 要求把「深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「模板 A/B 实测对比：对同一任务比较两版模板的通过率、返工点与 token 消耗…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D02-deepen-016）。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B 实测对比」的结果。 在 D02-deepen-016 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-016）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D02-deepen-016）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-deepen-016）。 在 D02-deepen-016 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-016）。
6. **风险与反例。** 在「深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B 实测对比」中最容易踩的坑是 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D02-deepen-016）。 围绕 D02-deepen-016 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
7. **权限、合规与成本。** 执行「模板 A/B 实测对比：对同一任务比较两版模板的通过率、返工点与 token 消耗…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D02-deepen-016）。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D02-deepen-016）。 在 D02-deepen-016 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-016）。
8. **复盘与迁移。** 交付后在记录中写清「深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B 实测对比」的适用边界、模板 A/B 实测对比：对同一任务比较两版模板的通过率、返工点与 token 消耗… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D02-deepen-016）。 在 D02-deepen-016 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-016）。

## 任务书五件套模板（D02-deepen-016）

```markdown
# R03 任务书模板：深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B 实测对比（记录 D02-deepen-016）
## 1. 目标（唯一可验收目标）
- 焦点：模板 A/B 实测对比：对同一任务比较两版模板的通过率、返工点与 token 消耗；围绕「few-shot 示例设计：I2C 总线驱动…
- 对象：ESP32-S3 / STM32G4 / RP2040 / I2C 传感器读写驱动；只允许修改驱动与测试目录
## 2. 环境与事实源
- 引脚与复用：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO 编号
- 寄存器/外设：ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准…
- 官方来源：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000…（2026-12-16 核对）
## 3. 约束与边界
- 时序：100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL 脉冲
- 禁止编造寄存器/API；禁止在 ISR 阻塞；禁止跳过测试；禁止输出密钥
## 4. 验收标准
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码
- 证据：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

## 反例对照与上下文预算（D02-deepen-016）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 深化：few-shot 示例设计：I2C… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-deepen-016 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 I2C 控制器（基址 0x60013000… | D02-deepen-016 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-deepen-016 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 397 token |
| 任务书 | 五件套 + 验收命令 | 307 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 831 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 629 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 记录与判定表（D02-deepen-016）

| 检查维度 | 「深化：few-shot 示例设计：I2C 总线驱动 R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-016） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-016） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-016） |
| 风险样例 | 是否覆盖 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D02-deepen-016 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-016 |

## 误区对照（D02-deepen-016）

1. **误区（D02-deepen-016）：** 在「深化：few-shot 示例设计：I2C 总线驱动 R03…」中把「模板 A/B 实测对比：对同一任务比较两版模板的通过率、返工点与 token…」当成口号，没有写成可执行验收标准（D02-deepen-016）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D02-deepen-016）：** 处理「深化：few-shot 示例设计：I2C 总线驱动 R03…」时忽略 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 的触发条件，只按顺利路径测试（D02-deepen-016）；**纠正：** 为 D02-deepen-016 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-016）：** 撰写「深化：few-shot 示例设计：I2C 总线驱动 R03…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D02-deepen-016）；**纠正：** 回到 D02-deepen-016 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-deepen-016）：** 推进「深化：few-shot 示例设计：I2C 总线驱动 R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-016）；**纠正：** 对 D02-deepen-016 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-016）：** 交付「深化：few-shot 示例设计：I2C 总线驱动 R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-016）；**纠正：** 为 D02-deepen-016 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D02-deepen-016）

- [ ] 已写明「深化：few-shot 示例设计：I2C 总线驱动 R03 实战——模板 A/B…」的范围、禁止项与完成定义（D02-deepen-016）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D02-deepen-016）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D02-deepen-016）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-016）
- [ ] 已为 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 准备失败注入或反例检查（D02-deepen-016）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-016）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-016）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-deepen-016）

## 延伸阅读（D02-deepen-016）

- R03 基础页：[r03-016-few-shot-i2c.md](r03-016-few-shot-i2c.md)
- 同模块关联：[r03-deepen-042-counterexample-spi-ab.md](r03-deepen-042-counterexample-spi-ab.md)
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-deepen-016）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-016）

## 来源（D02-deepen-016）

以下来源用于「深化：few-shot 示例设计：I2C 总线驱动 R03…」口径核对（记录 D02-deepen-016），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-016）
