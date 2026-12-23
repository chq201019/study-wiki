---
title: "深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档"
description: "交接与知识库归档：围绕「Buck 电源树项目多路电源上电时序不启动定位指南」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r04-010-rail-startup-debug.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档

面对「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「交接与知识库归档：围绕「Buck 电源树项目多路电源上电时序不启动定位指南」补充 Buck/LDO…」展开。本页记录 D05-deepen-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：Buck 电源树项目多路电源上…（D05-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D05-deepen-010 |
| 主题焦点 | 交接与知识库归档：围绕「Buck 电源树项目多路电源上电时序不启动定位指南」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D05-deepen-010 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D05-deepen-010 · 记录 D05-deepen-010 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D05-deepen-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-deepen-010 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D05-deepen-010） · 记录 D05-deepen-010 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D05-deepen-010 |

## 具体事实（10 项）（D05-deepen-010）

- **事实 1：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- **事实 3：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- **事实 4：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- **事实 6：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- **事实 7：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- **事实 8：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1932/4095、Vref 3300 mV 换算约 1556 mV；PWM 周期 3028 tick、占空比 521‰ 对应比较值 1578（D05-deepen-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）

## 场景拆解与适用边界：深化：Buck 电源树项目多路电源上…（D05-deepen-010）

「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」不假设读者已记住手册细节，因此把对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）。对 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 而言，特别要检查反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）。

场景补充（rail-startup-debug-handoff）：对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，当前核验版本与日期是 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D05-deepen-010） 记录（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）。

## 关键要点（8 条）（D05-deepen-010）

1. **范围与完成定义。** 「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」的第一项约束是写清目标与禁止项：只围绕交接与知识库归档：围绕「Buck 电源树项目多路电源上电时序不启动定位指南」补充 Buck… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D05-deepen-010 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D05-deepen-010）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）。本页输入标识 rail-startup-debug-handoff，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」涉及的核心事实包括 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D05-deepen-010：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）。步骤记录 D05-deepen-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」的通过标准不是“能跑”，而是空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D05-deepen-010）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）。
6. **失败模式与纠偏。** 「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」的风险清单至少包含反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D05-deepen-010）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D05-deepen-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）。复查安排（D05-deepen-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）。

### 调试最小闭环与假设记录（D05-deepen-010）

```bash
#  调试最小闭环（D05-deepen-010）
# 1) 固定环境、版本与基线
uname -a; git rev-parse --short HEAD; git diff --stat && git diff --check && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-010.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/波形解码
grep -n -m 20 -E 'ERROR|FAIL|panic|timeout|NACK|OVER|FAULT|OVF' /tmp/r04_D05-deepen-010.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-010.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-10 | 最可能是反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-deepen-010） |
| H2-10 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-deepen-010 |
| H3-10 | Buck/LDO 电源树与纹波供电或时序偏差 | 对照手册与示波器/日志 | 待复核时保留证据 |

## 核对矩阵：深化：Buck 电源树项目多路电源上…（D05-deepen-010）

| 检查维度 | 「深化：Buck 电源树项目多路电源上电时序不启动定位指南…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-deepen-010） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-deepen-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-deepen-010） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D05-deepen-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-deepen-010 |

## 常见误区（D05-deepen-010）

1. **误区（D05-deepen-010）：** 在「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接…」中把「交接与知识库归档：围绕「Buck 电源树项目多路电源上电时序不启动定位指南」…」当口号，没有写成可执行验收标准（D05-deepen-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D05-deepen-010）：** 处理「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D05-deepen-010）；**纠正：** 为 D05-deepen-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-deepen-010）：** 撰写「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D05-deepen-010）；**纠正：** 回到 D05-deepen-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D05-deepen-010）：** 推进「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接…」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-deepen-010）；**纠正：** 对 D05-deepen-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-deepen-010）：** 交付「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-deepen-010）；**纠正：** 为 D05-deepen-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D05-deepen-010）

- [ ] 已写明「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」的范围、禁止项与完成定义（D05-deepen-010）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）

## 延伸阅读（D05-deepen-010）

- 基础页：[r04-010-rail-startup-debug.md](r04-010-rail-startup-debug.md)
- 同模块关联：[r04-deepen-008-fault-inject-recovery-security.md](r04-deepen-008-fault-inject-recovery-security.md)
- 跨模块阅读 D08：[r04-001-large-refactor-split.md](../d08-ai-refactoring/r04-001-large-refactor-split.md)（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）

## 来源与核验日期（D05-deepen-010）

以下来源用于「深化：Buck 电源树项目多路电源上电时序不启动定位指南——…」口径核对（记录 D05-deepen-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-010）（补充：见「深化：Buck 电源树项目多路电源上电时序不启动定位指南——交接与知识库归档」）

---

**上一篇**：[专题：调试上下文打包与脱敏（上电时序）——版本升级与兼容性](./r04-deepen-009-debug-pack-redact-version.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连的最小可复现构建：AI 辅助调试实战](./r05-001-min-repro-wifi-provision.md)
