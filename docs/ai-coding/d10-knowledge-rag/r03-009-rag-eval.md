---
title: "RAG 评测集与指标：R03 总线场景实战"
description: "用黄金问答集评估召回率、引用正确率与拒答率；围绕 SPI 显示屏初始化与时序（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r03", "知识库与 RAG", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RAG 原始论文 · https://arxiv.org/abs/2005.11401 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# RAG 评测集与指标：R03 总线场景实战

本页从工程落地角度处理「RAG 评测集与指标：R03 总线场景实战」，重点是把「用黄金问答集评估召回率、引用正确率与拒答率；围绕 SPI 显示屏初始化与时序（ESP32-S3 /…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（SPI 显示屏初始化与时序）。 本页锚点：SCLK/MOSI/MISO/CS/DC/RST/BLK，电平 3.3 V…；SPI 模式 0，时钟 20–40 MHz（按屏规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「发送初始化序列后读回显示 ID/状态寄存器，刷新全屏色块检查花屏/偏移，注入 CS 毛刺与复位时序不足…」为准（核验日期 2026-12-16，记录 D10-new-009）。

## 本页事实速查（D10-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI 显示屏初始化与时序） · 记录 D10-new-009 |
| 主题焦点 | 用黄金问答集评估召回率、引用正确率与拒答率；围绕 SPI 显示屏初始化与时序（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D10-new-009 |
| 关键参数/锚点 | SCLK/MOSI/MISO/CS/DC/RST/BLK，电平 3.3 V…；SPI 模式 0，时钟 20–40 MHz（按屏规格），复位保持 ≥10 ms，初始化命令间隔满足数据手册；记录 D10-new-009 · 记录 D10-new-009 |
| 寄存器/事实/环境 | ESP32-S3 SPI2 控制器（基址 0x60024000，偏移以 ESP-IDF v5.5 spi_reg.h 为准）；STM32G4 SPI_CR1/CR2/SR/DR；RP2040 SPI 寄存器；手册依据：ESP32-S3 TRM SPI 章节与 ESP-IDF v5.5 spi_reg.h；STM32G4 RM0440… · 记录 D10-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-new-009 |
| 验收指标 | 发送初始化序列后读回显示 ID/状态寄存器，刷新全屏色块检查花屏/偏移，注入 CS 毛刺与复位时序不足；证据可追溯到需求编号与官方手册章节（D10-new-009） · 记录 D10-new-009 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI 章节与 ESP-IDF v5.5 spi_reg.h；STM32G4 RM0440 SPI 章节；ST7796/ILI9341 等屏控制器数据手册（按实际屏型号核对）；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D10-new-009 |

## 场景拆解与适用边界（D10-new-009）

rag-eval 页面（D10-new-009）回答的核心问题是：如何把「RAG 评测集与指标：R03 总线场景实战」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（SPI 显示屏初始化与时序）、准备 ESP-IDF ESP32-S3 SPI Flash 文档 章节、记录命令与 diff，以及把 用黄金问答集评估召回率、引用正确率与拒答率；围绕 SPI 显示屏初始化与时序（ESP32-S3 /… 纳入清单。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行 用黄金问答集评估召回率、引用正确率与拒答率；围绕 SPI 显示屏初始化与时序（ESP32-S3 /…。若出现 SPI 模式与屏规格不符、DC/CS 时序错位、未等待复位完成即发命令、DMA…，停止叠加补丁，回到最小复现并对照官方来源修正（编号 rag-eval）。

记录 D10-new-009 的复核提示：把 ESP-IDF ESP32-S3 SPI Flash 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 用黄金问答集评估召回率、引用正确率与拒答率；围绕 SPI 显示屏初始化与时序（ESP32-S3 /… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 rag-eval。

## 关键要点与操作口径（D10-new-009）

1. **目标与边界。** 「RAG 评测集与指标：R03 总线场景实战」的目标不是堆叠术语，而是把「用黄金问答集评估召回率、引用正确率与拒答率；围绕 SPI 显示屏初始化与时序（ESP32-S3…」变成可复跑的动作、参数与证据，默认只改允许目录。 对象是 ESP32-S3 / STM32G4 / RP2040（SPI 显示屏初始化与时序），所有结论都要落到 SCLK/MOSI/MISO/CS/DC/RST/BLK，电平 3.3 V…；SPI 模式 0，时钟 20–40 MHz（按屏规格），复位保持 ≥10 ms… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D10-new-009）。 本页记录 D10-new-009 要求把「RAG 评测集与指标：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「RAG 评测集与指标：R03 总线场景实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档 为主来源，ESP32-S3 SPI2 控制器（基址 0x60024000，偏移以 ESP-IDF v5.5 spi_reg.h 为准）；STM32G4 SPI_CR1/CR2/SR/DR；RP2040 SPI… 作为核对字段与反例来源。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「RAG 评测集与指标：R03 总线场景实战」的每次判断都能回溯到原始证据。 在 D10-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D10-new-009）。
3. **事实与参数。** 参数侧先记录 SCLK/MOSI/MISO/CS/DC/RST/BLK，电平 3.3 V…；SPI 模式 0，时钟 20–40 MHz（按屏规格），复位保持 ≥10 ms…；涉及寄存器或配置字段时按 ESP32-S3 SPI2 控制器（基址 0x60024000，偏移以 ESP-IDF v5.5 spi_reg.h 为准）；STM32G4 SPI_CR1/CR2/SR/DR；RP2040 SPI… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D10-new-009）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D10-new-009。 本页记录 D10-new-009 要求把「RAG 评测集与指标：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「RAG 评测集与指标：R03 总线场景实战」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「RAG 评测集与指标：R03 总线场景实战」的结果。 本页记录 D10-new-009 要求把「RAG 评测集与指标：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D10-new-009）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D10-new-009）。 在 D10-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D10-new-009）。
6. **风险与反例。** 在「RAG 评测集与指标：R03 总线场景实战」中最容易踩的坑是 SPI 模式与屏规格不符、DC/CS 时序错位、未等待复位完成即发命令、DMA 缓冲生命周期过短；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D10-new-009）。 对于 D10-new-009，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「用黄金问答集评估召回率、引用正确率与拒答率；围绕 SPI 显示屏初始化与时序（ESP32-S3…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D10-new-009）。 本页记录 D10-new-009 要求把「RAG 评测集与指标：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI 显示屏初始化与时序） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D10-new-009）。 本页结论只适用于已核验的 ESP32-S3 TRM SPI 章节与 ESP-IDF v5.5 spi_reg.h；STM32G4 RM0440 SPI 章节；ST7796/ILI9341 等屏控制器数据手册…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D10-new-009）。 在 D10-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D10-new-009）。

## RAG 索引与引用策略（D10-new-009）

```yaml
# R03 RAG 配置（记录 D10-new-009）
chunks:
  size_tokens: 600
  overlap: 80
  split_by: [heading, code_fence, register_table]
metadata:
  required: [chip, doc_version, section, url, verified_at]
filter: "chip == 'ESP32-S3 / STM32G4 / RP2040' and doc_version != ''"
retrieval:
  hybrid: true
  top_k: 8
  rerank: true
answer_policy:
  require_citation: true
  abstain_if_no_evidence: true
verify: "idf.py set-target esp32s3 && idf.py build"
```

| 切分对象 | 元数据字段 | 引用要求 | 拒答条件（D10-new-009） |
| --- | --- | --- | --- |
| 寄存器表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-new-009） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

## 检查维度对照表（D10-new-009）

| 检查维度 | 「RAG 评测集与指标：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D10-new-009） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D10-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D10-new-009） |
| 风险样例 | 是否覆盖 SPI 模式与屏规格不符、DC/CS 时序错位、未等待复位完成即发命令… | 反例、日志或测试用例 | 记录 D10-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D10-new-009 |

## 反模式与修正（D10-new-009）

1. **误区（D10-new-009）：** 在「RAG 评测集与指标：R03 总线场景实战」中把「用黄金问答集评估召回率、引用正确率与拒答率；围绕 SPI 显示屏初始化与时序…」当成口号，没有写成可执行验收标准（D10-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 发送初始化序列后读回显示 ID/状态寄存器，刷新全屏色块检查花屏/偏移，注入 CS…，留档输出与未覆盖边界。
2. **误区（D10-new-009）：** 处理「RAG 评测集与指标：R03 总线场景实战」时忽略 SPI 模式与屏规格不符、DC/CS 时序错位… 的触发条件，只按顺利路径测试（D10-new-009）；**纠正：** 为 D10-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-new-009）：** 撰写「RAG 评测集与指标：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D10-new-009）；**纠正：** 回到 D10-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D10-new-009）：** 推进「RAG 评测集与指标：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-new-009）；**纠正：** 对 D10-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-new-009）：** 交付「RAG 评测集与指标：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-new-009）；**纠正：** 为 D10-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D10-new-009）

- [ ] 已写明「RAG 评测集与指标：R03 总线场景实战」的范围、禁止项与完成定义（D10-new-009）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D10-new-009）
- [ ] 已确认关键参数 SCLK/MOSI/MISO/CS/DC/RST/BLK，电平 3.3 V…；SPI… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D10-new-009）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-new-009）
- [ ] 已为 SPI 模式与屏规格不符、DC/CS 时序错位… 准备失败注入或反例检查（D10-new-009）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-new-009）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-new-009）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D10-new-009）

## 相关页面与深化（D10-new-009）

- R03 配套深化页：[r03-deepen-009-rag-eval-version.md](r03-deepen-009-rag-eval-version.md)
- 同模块关联：[r03-008-anti-hallucination.md](r03-008-anti-hallucination.md)
- 跨模块阅读 D13：[r03-001-secrets.md](../d13-security-compliance/r03-001-secrets.md)（记录 D10-new-009）
- 专栏入口：[index.mdx](../index.mdx)（记录 D10-new-009）

## 来源核验（D10-new-009）

以下来源用于「RAG 评测集与指标：R03 总线场景实战」口径核对（记录 D10-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
