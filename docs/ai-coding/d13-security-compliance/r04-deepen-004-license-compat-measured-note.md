---
title: "深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录"
description: "实测数据与验证记录：围绕「R04 专题：开源许可证兼容审查（Buck 电源树）」补充 Buck/LDO 电源树与纹波 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r04", "安全、隐私与合规许可", "深化", "buck-power"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d13-security-compliance/r04-004-license-compat.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SPDX 许可证列表 · https://spdx.org/licenses/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录

「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」面向需要交付结果的读者：读完应能说清对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…、关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约… 与如何证明结果正确。 本页记录 D13-deepen-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 工程锚点表：深化：R04 专题：开源许可证兼容审…（D13-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D13-deepen-004 |
| 主题焦点 | 实测数据与验证记录：围绕「R04 专题：开源许可证兼容审查（Buck 电源树）」补充 Buck/LDO 电源树与纹波 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-004 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D13-deepen-004 · 记录 D13-deepen-004 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D13-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D13-deepen-004 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D13-deepen-004） · 记录 D13-deepen-004 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D13-deepen-004 |

## 核验事实列表（D13-deepen-004）

- **事实 1：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- **事实 2：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- **事实 3：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- **事实 4：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- **事实 6：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- **事实 7：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3545/4095、Vref 3300 mV 换算约 2856 mV；PWM 周期 4545 tick、占空比 441‰ 对应比较值 2004（D13-deepen-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）

## 场景拆解与适用边界：深化：R04 专题：开源许可证兼容审…（D13-deepen-004）

把「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

记录 D13-deepen-004 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D13-deepen-004）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

页面 D13-deepen-004 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 3545/4095、Vref 3300 mV → 2856 mV；周期 4545 tick、占空比 441‰ → 比较值 2004；3745 mA 经 55 mΩ 检流 → 2059 mV；输入 1845 token、输出 1045 token 按 0.30/1.20 美元每百万 token 估算 $0.001807。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）。

## 交付要点（8 条）（D13-deepen-004）

1. **范围与完成定义。** 处理「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」时先把完成定义落成可执行条件：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；改动范围限定在 Buck/LDO 电源树与纹波 的规格、实现、测试与验收证据（D13-deepen-004），不顺手重构无关模块。 记录 D13-deepen-004 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波 的规格、实现、测试与验收证据（D13-deepen-004）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）。 本页输入标识 license-compat-measured-note，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」涉及的核心事实包括 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D13-deepen-004：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 执行「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」时先把 实测数据与验证记录：围绕「R04 专题：开源许可证兼容审查（Buck 电源树）」补充… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D13-deepen-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）。 通过标准（D13-deepen-004）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）。 反例记录（D13-deepen-004）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）。 边界记录（D13-deepen-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）。
8. **归档复查与迁移。** 把 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO… 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）。 复查安排（D13-deepen-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）。

### 安全检查与数据分级（D13-deepen-004）

```bash
# R04 安全与许可核对（D13-deepen-004）
# 1) 扫描密钥与敏感文件，输出只保留命中位置不打印真值
git grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' || true
git status --short && git diff --check
# 2) 依赖许可证与 SBOM 线索（按项目选择）
# cargo audit / pip-audit / npm audit --omit=dev
# 3) 最小授权与脱敏复核：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认
# 4) 验收：idf.py set-target esp32s3 && idf.py build
```

| 数据级别 | 可进入上下文的形态 | 可用模型/工具 | 留痕要求（D13-deepen-004） |
| --- | --- | --- | --- |
| 公开 | 原始文档/公开代码 | 本地或云端 | 记录来源与日期 |
| 内部 | 脱敏后片段/摘要 | 经批准工具 | 记录 D13-deepen-004 |
| 机密 | 不进入云端上下文 | 仅本地受控环境 | 审批与审计日志 |
| 个人数据 | 去标识化或禁止 | 按合规评估 | DPA 与访问记录 |

## 风险矩阵：深化：R04 专题：开源许可证兼容审…（D13-deepen-004）

| 检查维度 | 「深化：R04 专题：开源许可证兼容审查（Buck 电源树…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D13-deepen-004） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D13-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D13-deepen-004） |
| 风险样例 | 是否覆盖 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D13-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D13-deepen-004 |

## 反模式提醒（D13-deepen-004）

1. **误区（D13-deepen-004）：** 在「深化：R04 专题：开源许可证兼容审查（Buck 电源树…」中把「实测数据与验证记录：围绕「R04 专题：开源许可证兼容审查（Buck 电源树…」当口号，没有写成可执行验收标准（D13-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D13-deepen-004）：** 处理「深化：R04 专题：开源许可证兼容审查（Buck 电源树…」时忽略 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D13-deepen-004）；**纠正：** 为 D13-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D13-deepen-004）：** 撰写「深化：R04 专题：开源许可证兼容审查（Buck 电源树…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D13-deepen-004）；**纠正：** 回到 D13-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D13-deepen-004）：** 推进「深化：R04 专题：开源许可证兼容审查（Buck 电源树…」时放任范围扩张、密钥进入上下文或无关文件被改写（D13-deepen-004）；**纠正：** 对 D13-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D13-deepen-004）：** 交付「深化：R04 专题：开源许可证兼容审查（Buck 电源树…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D13-deepen-004）；**纠正：** 为 D13-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D13-deepen-004）

- [ ] 已写明「深化：R04 专题：开源许可证兼容审查（Buck 电源树…」的范围、禁止项与完成定义（D13-deepen-004）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- [ ] 已为 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）

## 参考与互链（D13-deepen-004）

- R04 基础页：[r04-004-license-compat.md](r04-004-license-compat.md)
- 同模块关联：[r04-deepen-010-perm-recert-handoff.md](r04-deepen-010-perm-recert-handoff.md)（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- 跨模块阅读 D16：[r04-001-agents-md-rules.md](../d16-team-governance/r04-001-agents-md-rules.md)（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）

## 来源与核验日期（D13-deepen-004）

以下来源用于「深化：R04 专题：开源许可证兼容审查（Buck 电源树…」口径核对（记录 D13-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-004）（补充：见「深化：R04 专题：开源许可证兼容审查（Buck 电源树）——实测数据与验证记录」）
