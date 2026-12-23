---
title: "深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比"
description: "跨工具对比：围绕「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」补充 DAC 波形与滤波输出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r04-002-pwm-logic-capture.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比

面对「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「跨工具对比：围绕「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」补充 DAC…」展开。本页记录 D05-deepen-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 工程锚点表：深化：DAC 波形与滤波输出场景下的…（D05-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D05-deepen-002 |
| 主题焦点 | 跨工具对比：围绕「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」补充 DAC 波形与滤波输出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D05-deepen-002 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D05-deepen-002 · 记录 D05-deepen-002 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D05-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-deepen-002 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D05-deepen-002） · 记录 D05-deepen-002 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D05-deepen-002）；核验日期：2026-12-16 · 记录 D05-deepen-002 |

## 核验事实列表（D05-deepen-002）

- **事实 1：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- **事实 2：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- **事实 3：** 64 点正弦表在 10 kHz 采样率下输出基波 10000/64=156.25 Hz，若需 1 kHz 需每周期 10 点或 640 点表（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- **事实 4：** DMA 循环模式传输半传输/传输完成中断计数用于监控欠载与断流（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- **事实 5：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- **事实 6：** RC 低通截止频率需低于采样率/2 并按目标谐波衰减计算阶数（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- **事实 7：** 验收记录频率、幅值、失真与直流偏置，并注明示波器探头与负载条件（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- **事实 8：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1156/4095、Vref 3300 mV 换算约 931 mV；PWM 周期 2252 tick、占空比 546‰ 对应比较值 1230（D05-deepen-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）

## 场景拆解与适用边界：深化：DAC 波形与滤波输出场景下的…（D05-deepen-002）

围绕「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「跨工具对比：围绕「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」补充 DAC…」。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。对 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3… 而言，特别要检查查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。

对 pwm-logic-capture-cross-tool 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D05-deepen-002）。

## 交付要点（8 条）（D05-deepen-002）

1. **范围与完成定义。** 把「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D05-deepen-002 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出的规格、实现、测试与验收证据（D05-deepen-002）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与跨工具对比：围绕「DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码」补充 DAC… 直接相关的行号窗口。本页输入标识 pwm-logic-capture-cross-tool，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；寄存器/配置项按 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。核验口径 D05-deepen-002：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。步骤记录 D05-deepen-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」的验收把示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…。通过标准（D05-deepen-002）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。反例记录（D05-deepen-002）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。边界记录（D05-deepen-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出… 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。复查安排（D05-deepen-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）。

### 调试最小闭环与假设记录（D05-deepen-002）

```bash
#  调试最小闭环（D05-deepen-002）
# 1) 固定环境、版本与基线
uname -a; git rev-parse --short HEAD; git diff --stat && git diff --check && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-002.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/波形解码
grep -n -m 20 -E 'ERROR|FAIL|panic|timeout|NACK|OVER|FAULT|OVF' /tmp/r04_D05-deepen-002.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-002.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-02 | 最可能是查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-deepen-002） |
| H2-02 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-deepen-002 |
| H3-02 | DAC 波形与滤波输出供电或时序偏差 | 对照手册与示波器/日志 | 待复核时保留证据 |

## 风险矩阵：深化：DAC 波形与滤波输出场景下的…（D05-deepen-002）

| 检查维度 | 「深化：DAC 波形与滤波输出场景下的PWM…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-deepen-002） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-deepen-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-deepen-002） |
| 风险样例 | 是否覆盖查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D05-deepen-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-deepen-002 |

## 常见误区（D05-deepen-002）

1. **误区（D05-deepen-002）：** 在「深化：DAC 波形与滤波输出场景下的PWM…」中把「跨工具对比：围绕「DAC 波形与滤波输出场景下的PWM…」当口号，没有写成可执行验收标准（D05-deepen-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D05-deepen-002）：** 处理「深化：DAC 波形与滤波输出场景下的PWM…」时忽略查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D05-deepen-002）；**纠正：** 为 D05-deepen-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-deepen-002）：** 撰写「深化：DAC 波形与滤波输出场景下的PWM…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D05-deepen-002）；**纠正：** 回到 D05-deepen-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D05-deepen-002）：** 推进「深化：DAC 波形与滤波输出场景下的PWM…」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-deepen-002）；**纠正：** 对 D05-deepen-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-deepen-002）：** 交付「深化：DAC 波形与滤波输出场景下的PWM…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-deepen-002）；**纠正：** 为 D05-deepen-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D05-deepen-002）

- [ ] 已写明「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具…」的范围、禁止项与完成定义（D05-deepen-002）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- [ ] 已为查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）

## 参考与互链（D05-deepen-002）

- 基础页：[r04-002-pwm-logic-capture.md](r04-002-pwm-logic-capture.md)
- 同模块关联：[r04-deepen-003-firmware-core-dump-team.md](r04-deepen-003-firmware-core-dump-team.md)
- 跨模块阅读 D08：[r04-001-large-refactor-split.md](../d08-ai-refactoring/r04-001-large-refactor-split.md)（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）

## 来源与核验日期（D05-deepen-002）

以下来源用于「深化：DAC 波形与滤波输出场景下的PWM…」口径核对（记录 D05-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-002）（补充：见「深化：DAC 波形与滤波输出场景下的PWM 死区逻辑分析仪抓包解码——跨工具对比」）

---

**上一篇**：[ADC 跳动最小复现构造：电机编码器实战——失败案例与反例复盘](./r04-deepen-001-adc-noise-repro-failure.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[固件崩溃 core dump 与 GDB 回溯——面向PWM 死区的操作与验收——团队落地](./r04-deepen-003-firmware-core-dump-team.md)
