---
title: "许可证与供应链审查：Buck 电源树 R04 实战"
description: "核对依赖许可证、锁文件、SBOM 与可疑来源；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r04", "AI 辅助代码审查", "新写", "buck-power"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SPDX 许可证列表 · https://spdx.org/licenses/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 许可证与供应链审查：Buck 电源树 R04 实战

「许可证与供应链审查：Buck 电源树 R04 实战」的讨论对象是 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。 本页记录 D07-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 输入与约束锚点：许可证与供应链审查：Buck 电源树…（D07-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D07-new-006 |
| 主题焦点 | 核对依赖许可证、锁文件、SBOM 与可疑来源；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）给出可执行步骤、模板… · 记录 D07-new-006 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D07-new-006 · 记录 D07-new-006 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D07-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D07-new-006 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D07-new-006） · 记录 D07-new-006 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D07-new-006 |

## 事实与参数记录（D07-new-006）

- **事实 1：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- **事实 2：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- **事实 3：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- **事实 4：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- **事实 6：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- **事实 7：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3549/4095、Vref 3300 mV 换算约 2860 mV；PWM 周期 4645 tick、占空比 536‰ 对应比较值 2490（D07-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）

## 场景拆解与适用边界：许可证与供应链审查：Buck 电源树…（D07-new-006）

用「许可证与供应链审查：Buck 电源树 R04 实战」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

若要把本页 license-supply-review 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（D07-new-006）。

场景补充（license-supply-review）：对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，当前核验版本与日期是 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D07-new-006） 记录（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）。

## 操作要点（8 条）（D07-new-006）

1. **范围与完成定义。** 「许可证与供应链审查：Buck 电源树 R04 实战」的第一项约束是写清目标与禁止项：只围绕 核对依赖许可证、锁文件、SBOM 与可疑来源；结合 Buck/LDO 电源树与纹波… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D07-new-006 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波 的规格、实现、测试与验收证据（D07-new-006）。
2. **输入证据与上下文。** 为「许可证与供应链审查：Buck 电源树 R04 实战」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 license-supply-review，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；寄存器/配置项按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）。 核验口径 D07-new-006：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 执行「许可证与供应链审查：Buck 电源树 R04 实战」时先把 核对依赖许可证、锁文件、SBOM 与可疑来源；结合 Buck/LDO 电源树与纹波… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D07-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…：保留 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…，口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）。 通过标准（D07-new-006）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）。
6. **失败模式与纠偏。** 最常见失误是把 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 当成小问题跳过，结果在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）。 反例记录（D07-new-006）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D07-new-006） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）。 边界记录（D07-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /… 未退化后再切换并保留回滚路径（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）。 复查安排（D07-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）。

### 审查证据与严重度判定（D07-new-006）

```diff
# R04 审查关注样例（D07-new-006）
-  return status;  # 反例：忽略错误码、单位与边界
+  if (status != 0) { log_err(status, "D07-new-006"); return status; }
+  if (!buf || len > MAX_LEN) return E_INVALID_ARG;
+  /* 证据：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…；审查员：@firmware-owner */
```

| 严重度 | 判定条件 | 处置 | 证据（D07-new-006） |
| --- | --- | --- | --- |
| 阻断 | 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 | 修复并补回归用例 | 命令输出+diff |
| 重要 | 边界/错误码/单位不一致 | 复核并记录结论 | 记录 D07-new-006 |
| 建议 | 可读性与命名 | 不阻断合并 | 评审意见 |
| 误报 | 无法复现或无证据 | 标注理由关闭 | 记录 D07-new-006 |

## 记录与判定表：许可证与供应链审查：Buck 电源树…（D07-new-006）

| 检查维度 | 「许可证与供应链审查：Buck 电源树 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D07-new-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D07-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D07-new-006） |
| 风险样例 | 是否覆盖 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D07-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D07-new-006 |

## 误区与纠正（D07-new-006）

1. **误区（D07-new-006）：** 在「许可证与供应链审查：Buck 电源树 R04 实战」中把「核对依赖许可证、锁文件、SBOM 与可疑来源；结合 Buck/LDO…」当口号，没有写成可执行验收标准（D07-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D07-new-006）：** 处理「许可证与供应链审查：Buck 电源树 R04 实战」时忽略 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D07-new-006）；**纠正：** 为 D07-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D07-new-006）：** 撰写「许可证与供应链审查：Buck 电源树 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D07-new-006）；**纠正：** 回到 D07-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D07-new-006）：** 推进「许可证与供应链审查：Buck 电源树 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D07-new-006）；**纠正：** 对 D07-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D07-new-006）：** 交付「许可证与供应链审查：Buck 电源树 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D07-new-006）；**纠正：** 为 D07-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D07-new-006）

- [ ] 已写明「许可证与供应链审查：Buck 电源树 R04 实战」的范围、禁止项与完成定义（D07-new-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- [ ] 已为 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）

## 相关条目（D07-new-006）

- R04 配套深化页：[r04-deepen-006-license-supply-review-checklist.md](r04-deepen-006-license-supply-review-checklist.md)
- 同模块关联：[r04-009-pr-evidence-checklist.md](r04-009-pr-evidence-checklist.md)（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- 跨模块阅读 D10：[r04-001-chunking-code-fence.md](../d10-knowledge-rag/r04-001-chunking-code-fence.md)（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）

## 来源与核验日期（D07-new-006）

以下来源用于「许可证与供应链审查：Buck 电源树 R04 实战」口径核对（记录 D07-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-006）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-006）（补充：见「许可证与供应链审查：Buck 电源树 R04 实战」）
