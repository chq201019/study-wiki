---
title: "深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界"
description: "安全与权限边界：围绕「模型路由与降级策略——面向Buck 电源树的操作与验收」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d11-model-selection/r04-008-routing-degrade.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界

用「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D11-deepen-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 工程锚点表：深化：模型路由与降级策略——面向Bu…（D11-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D11-deepen-008 |
| 主题焦点 | 安全与权限边界：围绕「模型路由与降级策略——面向Buck 电源树的操作与验收」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-008 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D11-deepen-008 · 记录 D11-deepen-008 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D11-deepen-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D11-deepen-008 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D11-deepen-008） · 记录 D11-deepen-008 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D11-deepen-008 |

## 核验事实列表（D11-deepen-008）

- **事实 1：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- **事实 2：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- **事实 3：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- **事实 4：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- **事实 6：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- **事实 7：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1915/4095、Vref 3300 mV 换算约 1543 mV；PWM 周期 2915 tick、占空比 413‰ 对应比较值 1204（D11-deepen-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）

## 场景拆解与适用边界：深化：模型路由与降级策略——面向Bu…（D11-deepen-008）

把「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

本页 routing-degrade-security 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及安全与权限边界：围绕「模型路由与降级策略——面向Buck 电源树的操作与验收」补充 Buck… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D11-deepen-008）。

页面 D11-deepen-008 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1915/4095、Vref 3300 mV → 1543 mV；周期 2915 tick、占空比 413‰ → 比较值 1204；2115 mA 经 25 mΩ 检流 → 528 mV；输入 2815 token、输出 315 token 按 0.30/1.20 美元每百万 token 估算 \$0.001222。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。

## 交付要点（8 条）（D11-deepen-008）

1. **范围与完成定义。** 「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」的第一项约束是写清目标与禁止项：只围绕安全与权限边界：围绕「模型路由与降级策略——面向Buck 电源树的操作与验收」补充 Buck… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D11-deepen-008 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D11-deepen-008）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的版本过滤；与安全与权限边界：围绕「模型路由与降级策略——面向Buck 电源树的操作与验收」补充 Buck… 无关的长日志先裁剪成带路径的索引。本页输入标识 routing-degrade-security，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 核对复位值与写后读回（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。核验口径 D11-deepen-008：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。步骤记录 D11-deepen-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…，口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。通过标准（D11-deepen-008）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。
6. **失败模式与纠偏。** 重点检查反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。反例记录（D11-deepen-008）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。边界记录（D11-deepen-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /… 未退化后再切换并保留回滚路径（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。复查安排（D11-deepen-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）。

### 模型容量测算与基准脚本（D11-deepen-008）

```bash
#  模型选型核验（D11-deepen-008）
# 1) 查看本机资源与已安装模型
nproc; free -h; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null || true
ollama list 2>/dev/null || true
# 2) 固定任务集与上下文长度，记录 TTFT、tokens/s、峰值内存
idf.py set-target esp32s3 && idf.py build
# 3) 预算口径：评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-008）
# 4) 核对模型 ID、版本日期与官方价格页，避免使用已弃用模型
```

| 选型维度 | 本地/云端核对项 | 估算口径 | 证据（D11-deepen-008） |
| --- | --- | --- | --- |
| 内存/显存 | 权重 + KV cache + 运行时开销 | 参数量×量化位宽/8 + cache | 记录 D11-deepen-008 |
| 延迟 | TTFT 与 tokens/s | 固定 10 个任务重复 3 次 | 均值/最大值 |
| 成本 | GPU 小时或每百万 token | 按任务总输入输出折算 | 记录 D11-deepen-008 |
| 降级 | 云端失败切本地或小模型 | 阈值与回退顺序 | 演练记录 |

## 风险矩阵：深化：模型路由与降级策略——面向Bu…（D11-deepen-008）

| 检查维度 | 「深化：模型路由与降级策略——面向Buck…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D11-deepen-008） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D11-deepen-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D11-deepen-008） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D11-deepen-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D11-deepen-008 |

## 误区与纠正（D11-deepen-008）

1. **误区（D11-deepen-008）：** 在「深化：模型路由与降级策略——面向Buck…」中把「安全与权限边界：围绕「模型路由与降级策略——面向Buck…」当口号，没有写成可执行验收标准（D11-deepen-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D11-deepen-008）：** 处理「深化：模型路由与降级策略——面向Buck…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D11-deepen-008）；**纠正：** 为 D11-deepen-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D11-deepen-008）：** 撰写「深化：模型路由与降级策略——面向Buck…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D11-deepen-008）；**纠正：** 回到 D11-deepen-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D11-deepen-008）：** 推进「深化：模型路由与降级策略——面向Buck…」时放任范围扩张、密钥进入上下文或无关文件被改写（D11-deepen-008）；**纠正：** 对 D11-deepen-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D11-deepen-008）：** 交付「深化：模型路由与降级策略——面向Buck…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D11-deepen-008）；**纠正：** 为 D11-deepen-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D11-deepen-008）

- [ ] 已写明「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边…」的范围、禁止项与完成定义（D11-deepen-008）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）

## 参考与互链（D11-deepen-008）

- 基础页：[r04-008-routing-degrade.md](r04-008-routing-degrade.md)
- 同模块关联：[r04-deepen-007-latency-cost-bench-cost.md](r04-deepen-007-latency-cost-bench-cost.md)（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- 跨模块阅读 D14：[r04-001-fake-api.md](../d14-hallucination-verification/r04-001-fake-api.md)（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）

## 来源与核验日期（D11-deepen-008）

以下来源用于「深化：模型路由与降级策略——面向Buck…」口径核对（记录 D11-deepen-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-008）（补充：见「深化：模型路由与降级策略——面向Buck 电源树的操作与验收——安全与权限边界」）

---

**上一篇**：[上电时序与低功耗唤醒场景下的延迟、吞吐与成本实测——成本与配额复盘](./r04-deepen-007-latency-cost-bench-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：本地代码模型固定任务集实测（电机编码器）——版本升级与兼容性](./r04-deepen-009-code-eval-taskset-version.md)
