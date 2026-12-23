---
title: "ADC 采样校准项目权限复核与最小授权指南"
description: "定期复核工具权限、令牌范围与离职回收；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "adc-sample"]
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

# ADC 采样校准项目权限复核与最小授权指南

把「ADC 采样校准项目权限复核与最小授权指南」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D13-new-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 本页事实锚点：ADC 采样校准项目权限复核与最小授…（D13-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D13-new-010 |
| 主题焦点 | 定期复核工具权限、令牌范围与离职回收；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D13-new-010 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D13-new-010 · 记录 D13-new-010 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D13-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D13-new-010 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D13-new-010） · 记录 D13-new-010 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D13-new-010 |

## 可核验事实清单（D13-new-010）

- **事实 1：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- **事实 2：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- **事实 3：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- **事实 4：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- **事实 5：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- **事实 6：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- **事实 7：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- **事实 8：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 18/4095、Vref 3300 mV 换算约 14 mV；PWM 周期 1114 tick、占空比 209‰ 对应比较值 233（D13-new-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）

## 场景拆解与适用边界：ADC 采样校准项目权限复核与最小授…（D13-new-010）

「ADC 采样校准项目权限复核与最小授权指南」不假设读者已记住手册细节，因此把对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

若要把本页 perm-recert 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D13-new-010）。

若本页 perm-recert 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D13-new-010 中写明旧结论、新结论与复查日期。

## 核心操作要点（D13-new-010）

1. **范围与完成定义。** 「ADC 采样校准项目权限复核与最小授权指南」的第一项约束是写清目标与禁止项：只围绕定期复核工具权限、令牌范围与离职回收；结合 ADC 采样与校准（ESP32-S3 ADC1… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D13-new-010 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D13-new-010）。
2. **输入证据与上下文。** 上下文从 ESP-IDF ESP32-S3 ADC oneshot 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与定期复核工具权限、令牌范围与离职回收；结合 ADC 采样与校准（ESP32-S3 ADC1… 直接相关的行号窗口。本页输入标识 perm-recert，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；寄存器/配置项按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「ADC 采样校准项目权限复核与最小授权指南」）。核验口径 D13-new-010：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与定期复核工具权限、令牌范围与离职回收；结合 ADC 采样与校准（ESP32-S3 ADC1… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D13-new-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「ADC 采样校准项目权限复核与最小授权指南」的验收把输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。通过标准（D13-new-010）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本（补充：见「ADC 采样校准项目权限复核与最小授权指南」）。反例记录（D13-new-010）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「ADC 采样校准项目权限复核与最小授权指南」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「ADC 采样校准项目权限复核与最小授权指南」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D13-new-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）。
8. **归档复查与迁移。** 交付后写清「ADC 采样校准项目权限复核与最小授权指南」的适用边界、定期复核工具权限、令牌范围与离职回收；结合 ADC 采样与校准（ESP32-S3 ADC1… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D13-new-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「ADC 采样校准项目权限复核与最小授权指南」）。

### 安全检查与数据分级（D13-new-010）

```bash
#  安全与许可核对（D13-new-010）
# 1) 扫描密钥与敏感文件，输出只保留命中位置不打印真值
git grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' || true
git status --short && git diff --check
# 2) 依赖许可证与 SBOM 线索（按项目选择）
# cargo audit / pip-audit / npm audit --omit=dev
# 3) 最小授权与脱敏复核：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认
# 4) 验收：idf.py set-target esp32s3 && idf.py build
```

| 数据级别 | 可进入上下文的形态 | 可用模型/工具 | 留痕要求（D13-new-010） |
| --- | --- | --- | --- |
| 公开 | 原始文档/公开代码 | 本地或云端 | 记录来源与日期 |
| 内部 | 脱敏后片段/摘要 | 经批准工具 | 记录 D13-new-010 |
| 机密 | 不进入云端上下文 | 仅本地受控环境 | 审批与审计日志 |
| 个人数据 | 去标识化或禁止 | 按合规评估 | DPA 与访问记录 |

## 判定矩阵与证据：ADC 采样校准项目权限复核与最小授…（D13-new-010）

| 检查维度 | 「ADC 采样校准项目权限复核与最小授权指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D13-new-010） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D13-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D13-new-010） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D13-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D13-new-010 |

## 常见误区（D13-new-010）

1. **误区（D13-new-010）：** 在「ADC 采样校准项目权限复核与最小授权指南」中把「定期复核工具权限、令牌范围与离职回收；结合 ADC 采样与校准…」当口号，没有写成可执行验收标准（D13-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D13-new-010）：** 处理「ADC 采样校准项目权限复核与最小授权指南」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D13-new-010）；**纠正：** 为 D13-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D13-new-010）：** 撰写「ADC 采样校准项目权限复核与最小授权指南」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D13-new-010）；**纠正：** 回到 D13-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D13-new-010）：** 推进「ADC 采样校准项目权限复核与最小授权指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D13-new-010）；**纠正：** 对 D13-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D13-new-010）：** 交付「ADC 采样校准项目权限复核与最小授权指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D13-new-010）；**纠正：** 为 D13-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D13-new-010）

- [ ] 已写明「ADC 采样校准项目权限复核与最小授权指南」的范围、禁止项与完成定义（D13-new-010）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）

## 关联页面（D13-new-010）

- 配套深化页：[r04-deepen-010-perm-recert-handoff.md](r04-deepen-010-perm-recert-handoff.md)
- 同模块关联：[r04-008-redteam-injection.md](r04-008-redteam-injection.md)
- 跨模块阅读 D16：[r04-001-agents-md-rules.md](../d16-team-governance/r04-001-agents-md-rules.md)（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「ADC 采样校准项目权限复核与最小授权指南」）

## 来源与核验日期（D13-new-010）

以下来源用于「ADC 采样校准项目权限复核与最小授权指南」口径核对（记录 D13-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-010）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-010）（补充：见「ADC 采样校准项目权限复核与最小授权指南」）

---

**上一篇**：[专题：合规材料与 DPA 清单（电源保护）](./r04-009-compliance-dpa.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[固件签名密钥与生产烧录安全：电池充电实战](./r04-011-firmware-key-handling.md)
