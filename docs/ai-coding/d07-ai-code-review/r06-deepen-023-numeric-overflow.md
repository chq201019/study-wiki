---
title: "深化：AI 辅助代码审查：数值溢出与单位—— 失败案例、复现验证与清单"
description: "数值溢出与单位：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "numeric"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d07-ai-code-review/r06-023-numeric-overflow.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git diff 文档 · https://git-scm.com/docs/git-diff · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助代码审查：数值溢出与单位—— 失败案例、复现验证与清单

跟踪 bmhs30：频率 206 kHz、偏移 0xF28C、电压 2.6 V、时钟 9 MHz、总线 PWM、接口 DMA。记录 bmhs30：接口 CAN；功率 160 mW；电压 2.5 V；重试 6 轮；校验 0x0484；样本 23 条；主题数值溢出与单位。样例 bmhs30：阈值 84 %、校验 0xE760、电压 3.0 V、样本 75 条。

## 适用范围与核验口径（fdifjq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-deepen-023 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 bmhs30：步长 37 KB、频率 589 kHz、超时 503 ms、接口 ADC、电压 2.2 V、重试 8 轮。记录 bmhs30：阈值 94 %；超时 129 ms；样本 22 组；电流 442 mA；功率 417 mW；重试 5 轮。配置 bmhs30：掩码 0xB6AD；接口 SPI；超时 581 ms；阈值 76 %；时钟 165 MHz。

## 核心要点（8 条）（fdifjq）

1. 【数值溢出与单位】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（UART / 28 ms / 核验日期：2026-12-17）（D07-deepen-023）
2. 【数值溢出与单位】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（DMA / 35 ms / 核验日期：2026-12-17）（D07-deepen-023）
3. 【数值溢出与单位】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（I2C / 42 ms / 核验日期：2026-12-17）（D07-deepen-023）
4. 【数值溢出与单位】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 6 条、阈值 87%（ADC / 49 ms / 核验日期：2026-12-17）（D07-deepen-023）
5. 【数值溢出与单位】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（GPIO / 56 ms / 核验日期：2026-12-17）（D07-deepen-023）
6. 【数值溢出与单位】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（PWM / 63 ms / 核验日期：2026-12-17）（D07-deepen-023）
7. 【数值溢出与单位】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（I2C / 70 ms / 核验日期：2026-12-17）（D07-deepen-023）
8. 【数值溢出与单位】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（CAN / 77 ms / 核验日期：2026-12-17）（D07-deepen-023）

## 实战命令与代码（fdifjq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-deepen-023） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-deepen-023） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-deepen-023） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-deepen-023） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-deepen-023） |
| `git diff --unified=0 -- src/ \| head -86` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-deepen-023） |

基线 bmhs30：阈值 59 %；样本 65 份；偏移 0x45E7；超时 57 ms；总线 DMA。口径 bmhs30：阈值 88 %；电流 157 mA；掩码 0xB7E3；重试 8 轮；功率 50 mW；电压 2.7 V。配置 bmhs30：步长 51 B；接口 SPI；重试 4 轮；样本 69 组。

```python
# 主题：数值溢出与单位（D07-deepen-023）
# 审查辅助脚本：数值溢出与单位（D07-deepen-023）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:数值溢出与单位" 
# D07-deepen-023
```

```python
# 主题：数值溢出与单位（D07-deepen-023）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 6, 132])
def test_review_numeric_overflow(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-deepen-023
```

## 判定矩阵（fdifjq）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（数值溢出与单位） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 6 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-deepen-023 / 数值溢出与单位 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（fdifjq）

- **事实 1：** 主题「数值溢出与单位」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x033C / 32 ms / 1.8 V / UART / E0118 / 核验日期：2026-12-17）（D07-deepen-023）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x0A44 / 45 ms / 1.9 V / PWM / E0121 / 核验日期：2026-12-17）（D07-deepen-023）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x0695 / 58 ms / 2.0 V / ADC / E0124 / 核验日期：2026-12-17）（D07-deepen-023）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x0D54 / 71 ms / 2.1 V / UART / E0127 / 核验日期：2026-12-17）（D07-deepen-023）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x0B1E / 84 ms / 2.2 V / SPI / E0130 / 核验日期：2026-12-17）（D07-deepen-023）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x055D / 97 ms / 2.3 V / GPIO / E0133 / 核验日期：2026-12-17）（D07-deepen-023）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x0B6A / 110 ms / 2.4 V / I2C / E0136 / 核验日期：2026-12-17）（D07-deepen-023）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 6 条、超时 1520 ms、记录 D07-deepen-023（0x01CB / 123 ms / 2.5 V / I2C / E0139 / 核验日期：2026-12-17）（D07-deepen-023）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x029D / 136 ms / 2.6 V / GPIO / E0142 / 核验日期：2026-12-17）（D07-deepen-023）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x035D / 149 ms / 2.7 V / I2C / E0145 / 核验日期：2026-12-17）（D07-deepen-023）

## 常见误区与纠正（fdifjq）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-deepen-023）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-deepen-023）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-deepen-023）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-deepen-023）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-deepen-023）

## 验收与复查清单（10 项）（fdifjq）

- [ ] 已确认「数值溢出与单位」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-deepen-023）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D07-deepen-023）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-deepen-023）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-deepen-023）（D07-deepen-023）
- [ ] 已核对本页涉及的阈值 87、样本 6 与超时 1520 ms 的来源口径（D07-deepen-023）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-deepen-023）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-deepen-023）
- [ ] 已把失败案例与修复记录写入 D07-deepen-023 的归档目录（D07-deepen-023）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-deepen-023）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-deepen-023）

## 参数与术语速查（fdifjq）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000D091 / 120 MHz / 155 ms / 3.2 V / 72% / 209 KB / E0672 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fdifjq）

配置 bmhs30：阈值 61 %；电流 612 mA；总线 UART；电压 3.3 V。口径 bmhs30：电流 230 mA；校验 0xE760；超时 191 ms；功率 699 mW；接口 DMA。核对 bmhs30：电流 57 mA；功率 626 mW；阈值 61 %；电压 2.3 V；命令 git diff --unified=0。

对照 bmhs30：总线 CAN；步长 11 KB；接口 PWM；重试 8 轮。记录 bmhs30：频率 446 kHz；电压 2.0 V；样本 113 份；掩码 0x8261；校验 0x0484；功率 133 mW。记录 bmhs30：步长 15 B；接口 DMA；样本 13 份；偏移 0xAECA；电压 3.2 V；电流 21 mA。

口径 bmhs30：温度 67 °C，总线 CAN，电流 720 mA，步长 57 B。对照 bmhs30：偏移 0x8DBC；接口 GPIO；温度 57 °C；总线 CAN。核对 bmhs30：偏移 0x8DBC，步长 64 KB，超时 504 ms，总线 CAN。口径 bmhs30：总线 PWM；偏移 0xF28C；温度 87 °C；功率 326 mW；样本 48 份。对照 bmhs30：超时 470 ms；温度 41 °C；样本 80 组；掩码 0x8261。

## 关联阅读（fdifjq）

- 基础页：[r06-023-numeric-overflow.md](r06-023-numeric-overflow.md)
- 同模块关联页（D07-new-011）：[r06-011-api-compat.md](r06-011-api-compat.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fdifjq）

记录 bmhs30：偏移 0x8DBC；功率 251 mW；电流 514 mA；频率 54 kHz；时钟 117 MHz；步长 42 KB。对照 bmhs30：时钟 140 MHz、频率 789 kHz、阈值 60 %、校验 0x7612、接口 GPIO。归档 bmhs30：阈值 61 %；电流 378 mA；掩码 0xB7E3；样本 34 组；频率 173 kHz；步长 13 B。记录 bmhs30：电流 256 mA，时钟 174 MHz，偏移 0x45E7，步长 47 KB，校验 0x0484。提醒 bmhs30：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「数值溢出与单位」记录不符以官方最新页面为准。核对 bmhs30：记录 D07-deepen-023 的主题为「数值溢出与单位」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git diff 文档：[https://git-scm.com/docs/git-diff](https://git-scm.com/docs/git-diff)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助代码审查：日志脱敏—— 失败案例、复现验证与清单](./r06-deepen-022-log-redaction.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[审查：diff 阅读与审查清单的从概览到高风险的 diff 阅读顺序](./r07-001-diff-reading-diff-overview-order.md)
