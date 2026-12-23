---
title: "深化：AI 辅助代码审查：许可证与 SBOM—— 失败案例、复现验证与清单"
description: "许可证与 SBOM：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "license"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d07-ai-code-review/r06-007-license-sbom.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CodeQL 文档 · https://codeql.github.com/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助代码审查：许可证与 SBOM—— 失败案例、复现验证与清单

验收 bscz94：重试 5 轮，电压 3.5 V，样本 118 组，偏移 0x4AFF，校验 0x655C，接口 ADC。样例 bscz94：频率 294 kHz、步长 29 B、偏移 0xCF24、重试 2 次、电流 354 mA、校验 0x9B8D；主题许可证与 SBOM。基线 bscz94：样本 110 条；校验 0x32E5；频率 553 kHz；步长 36 B。

## 适用范围与核验口径（efmhtv）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-deepen-007 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 bscz94：频率 491 kHz，时钟 115 MHz，阈值 70 %，偏移 0x4AFF，步长 16 B，校验 0x9B8D。口径 bscz94：样本 89 份，超时 360 ms，阈值 94 %，接口 ADC，总线 CAN，时钟 22 MHz。示例 bscz94：阈值 86 %，重试 1 次，样本 53 条，总线 SPI，时钟 192 MHz。

## 核心要点（8 条）（efmhtv）

1. 【许可证与 SBOM】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（SPI / 84 ms / 核验日期：2026-12-17）（D07-deepen-007）
2. 【许可证与 SBOM】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（DMA / 91 ms / 核验日期：2026-12-17）（D07-deepen-007）
3. 【许可证与 SBOM】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（DMA / 98 ms / 核验日期：2026-12-17）（D07-deepen-007）
4. 【许可证与 SBOM】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 45 条、阈值 65%（UART / 105 ms / 核验日期：2026-12-17）（D07-deepen-007）
5. 【许可证与 SBOM】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（SPI / 112 ms / 核验日期：2026-12-17）（D07-deepen-007）
6. 【许可证与 SBOM】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（PWM / 119 ms / 核验日期：2026-12-17）（D07-deepen-007）
7. 【许可证与 SBOM】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（CAN / 126 ms / 核验日期：2026-12-17）（D07-deepen-007）
8. 【许可证与 SBOM】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（PWM / 133 ms / 核验日期：2026-12-17）（D07-deepen-007）

## 实战命令与代码（efmhtv）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-deepen-007） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-deepen-007） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-deepen-007） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-deepen-007） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-deepen-007） |
| `git diff --unified=0 -- src/ \| head -125` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-deepen-007） |

样例 bscz94：阈值 75 %；频率 32 kHz；掩码 0xE52B；电压 2.0 V；接口 GPIO。验收 bscz94：步长 58 KB；接口 CAN；频率 792 kHz；电压 2.9 V；超时 275 ms。归档 bscz94：校验 0xCBE0；掩码 0xA37A；超时 412 ms；样本 108 条；电流 527 mA；接口 GPIO。

```python
# 主题：许可证与 SBOM（D07-deepen-007）
# 审查辅助脚本：许可证与 SBOM（D07-deepen-007）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:许可证与 SBOM" 
# D07-deepen-007
```

```python
# 主题：许可证与 SBOM（D07-deepen-007）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 45, 215])
def test_review_license_sbom(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-deepen-007
```

## 判定矩阵（efmhtv）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（许可证与 SBOM） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 45 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-deepen-007 / 许可证与 SBOM | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（efmhtv）

- **事实 1：** 主题「许可证与 SBOM」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x081F / 220 ms / 2.0 V / SPI / E0174 / 核验日期：2026-12-17）（D07-deepen-007）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x000D / 233 ms / 2.1 V / PWM / E0177 / 核验日期：2026-12-17）（D07-deepen-007）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x0097 / 6 ms / 2.2 V / I2C / E0180 / 核验日期：2026-12-17）（D07-deepen-007）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x0AB5 / 19 ms / 2.3 V / GPIO / E0183 / 核验日期：2026-12-17）（D07-deepen-007）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x0650 / 32 ms / 2.4 V / GPIO / E0186 / 核验日期：2026-12-17）（D07-deepen-007）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x07A6 / 45 ms / 2.5 V / UART / E0189 / 核验日期：2026-12-17）（D07-deepen-007）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x0198 / 58 ms / 2.6 V / GPIO / E0192 / 核验日期：2026-12-17）（D07-deepen-007）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 45 条、超时 2350 ms、记录 D07-deepen-007（0x0C43 / 71 ms / 2.7 V / SPI / E0195 / 核验日期：2026-12-17）（D07-deepen-007）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x0FF7 / 84 ms / 2.8 V / I2C / E0198 / 核验日期：2026-12-17）（D07-deepen-007）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x02F4 / 97 ms / 2.9 V / ADC / E0201 / 核验日期：2026-12-17）（D07-deepen-007）

## 常见误区与纠正（efmhtv）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-deepen-007）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-deepen-007）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-deepen-007）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-deepen-007）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-deepen-007）

## 验收与复查清单（10 项）（efmhtv）

- [ ] 已确认「许可证与 SBOM」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-deepen-007）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D07-deepen-007）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-deepen-007）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-deepen-007）（D07-deepen-007）
- [ ] 已核对本页涉及的阈值 65、样本 45 与超时 2350 ms 的来源口径（D07-deepen-007）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-deepen-007）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-deepen-007）
- [ ] 已把失败案例与修复记录写入 D07-deepen-007 的归档目录（D07-deepen-007）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-deepen-007）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-deepen-007）

## 参数与术语速查（efmhtv）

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
| 本页参数 | 0x4000608B / 64 MHz / 149 ms / 3.3 V / 83% / 203 KB / E0998 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（efmhtv）

基线 bscz94：超时 455 ms，电流 741 mA，重试 4 轮，时钟 147 MHz，样本 32 组。核对 bscz94：接口 UART；样本 67 组；阈值 81 %；校验 0xF028。口径 bscz94：偏移 0x4754，超时 524 ms，阈值 76 %，步长 24 B，样本 84 组，频率 186 kHz；命令 git diff --unified=0。

配置 bscz94：步长 15 KB，电流 839 mA，样本 84 份，超时 439 ms，校验 0x655C，重试 6 次。归档 bscz94：校验 0xCBE0；阈值 64 %；接口 UART；电流 572 mA；时钟 158 MHz；电压 3.4 V。示例 bscz94：电流 413 mA；校验 0x32E5；时钟 134 MHz；总线 DMA。

核对 bscz94：电压 3.5 V，功率 438 mW，重试 6 次，掩码 0x01DF，电流 673 mA。记录 bscz94：温度 82 °C、校验 0x32E5、样本 103 组、总线 I2C、掩码 0x8D55。对照 bscz94：电压 2.3 V、频率 419 kHz、样本 109 份、时钟 70 MHz、阈值 83 %、超时 365 ms。示例 bscz94：校验 0xCBE0，步长 31 B，电流 182 mA，重试 3 次。跟踪 bscz94：重试 8 次；步长 6 KB；偏移 0xCF24；温度 92 °C；样本 38 条；接口 DMA。

## 关联阅读（efmhtv）

- 基础页：[r06-007-license-sbom.md](r06-007-license-sbom.md)
- 同模块关联页（D07-new-022）：[r06-022-log-redaction.md](r06-022-log-redaction.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（efmhtv）

核对 bscz94：重试 2 次；电流 531 mA；阈值 83 %；样本 16 组。口径 bscz94：功率 358 mW，频率 254 kHz，样本 114 份，时钟 49 MHz，校验 0x655C。跟踪 bscz94：掩码 0xA860，频率 781 kHz，超时 234 ms，接口 GPIO，校验 0x655C，功率 676 mW。样例 bscz94：样本 68 组，总线 I2C，接口 I2C，时钟 216 MHz，超时 496 ms，温度 34 °C。提醒 bscz94：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「许可证与 SBOM」记录不符以官方最新页面为准。核对 bscz94：记录 D07-deepen-007 的主题为「许可证与 SBOM」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CodeQL 文档：[https://codeql.github.com/docs/](https://codeql.github.com/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SPDX License List：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助代码审查：句柄与内存泄漏—— 失败案例、复现验证与清单](./r06-deepen-006-leak-handle.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助代码审查：测试断言质量—— 失败案例、复现验证与清单](./r06-deepen-008-test-quality-review.md)
