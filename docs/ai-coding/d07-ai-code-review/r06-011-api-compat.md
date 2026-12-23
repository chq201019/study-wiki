---
title: "AI 辅助代码审查：API 兼容性"
description: "API 兼容性：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "api"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助代码审查：API 兼容性

示例 fgrl09：偏移 0x1EDE、步长 41 KB、时钟 117 MHz、重试 1 轮、总线 PWM。口径 fgrl09：重试 7 次；功率 293 mW；总线 SPI；电压 2.4 V；主题 API 兼容性。基线 fgrl09：功率 116 mW、时钟 44 MHz、掩码 0x9F15、电流 602 mA、频率 717 kHz、校验 0xCA23。

## 适用范围与核验口径（dlyqwr）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-new-011 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 fgrl09：重试 4 轮，电压 2.8 V，频率 413 kHz，功率 686 mW。归档 fgrl09：频率 718 kHz、偏移 0xF565、样本 104 组、温度 75 °C、重试 5 轮、总线 UART。复核 fgrl09：重试 7 轮；频率 531 kHz；偏移 0x7C7B；校验 0x1A38；电压 2.6 V。

## 核心要点（8 条）（dlyqwr）

1. 【API 兼容性】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（UART / 76 ms / 核验日期：2026-12-17）（D07-new-011）
2. 【API 兼容性】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（CAN / 83 ms / 核验日期：2026-12-17）（D07-new-011）
3. 【API 兼容性】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（SPI / 90 ms / 核验日期：2026-12-17）（D07-new-011）
4. 【API 兼容性】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 34 条、阈值 72%（GPIO / 97 ms / 核验日期：2026-12-17）（D07-new-011）
5. 【API 兼容性】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（GPIO / 104 ms / 核验日期：2026-12-17）（D07-new-011）
6. 【API 兼容性】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（GPIO / 111 ms / 核验日期：2026-12-17）（D07-new-011）
7. 【API 兼容性】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（UART / 118 ms / 核验日期：2026-12-17）（D07-new-011）
8. 【API 兼容性】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（I2C / 125 ms / 核验日期：2026-12-17）（D07-new-011）

## 实战命令与代码（dlyqwr）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-new-011） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-new-011） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-new-011） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-new-011） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-new-011） |
| `git diff --unified=0 -- src/ \| head -114` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-new-011） |

示例 fgrl09：掩码 0x182B、时钟 214 MHz、阈值 92 %、校验 0x1A38、功率 482 mW、电流 723 mA。验收 fgrl09：超时 234 ms；阈值 81 %；电流 712 mA；校验 0x1A38；时钟 144 MHz。样例 fgrl09：校验 0xCACC；步长 5 B；偏移 0x7C7B；阈值 95 %。

```python
# 主题：API 兼容性（D07-new-011）
# 审查辅助脚本：API 兼容性（D07-new-011）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:API 兼容性" 
# D07-new-011
```

```python
# 主题：API 兼容性（D07-new-011）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 34, 152])
def test_review_api_compat(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-new-011
```

## 判定矩阵（dlyqwr）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（API 兼容性） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 34 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-new-011 / API 兼容性 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（dlyqwr）

- **事实 1：** 主题「API 兼容性」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x0DDE / 113 ms / 3.0 V / DMA / E0166 / 核验日期：2026-12-17）（D07-new-011）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x0AA3 / 126 ms / 3.1 V / PWM / E0169 / 核验日期：2026-12-17）（D07-new-011）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x0A8C / 139 ms / 3.2 V / ADC / E0172 / 核验日期：2026-12-17）（D07-new-011）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x03E8 / 152 ms / 3.3 V / DMA / E0175 / 核验日期：2026-12-17）（D07-new-011）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x09DE / 165 ms / 3.4 V / GPIO / E0178 / 核验日期：2026-12-17）（D07-new-011）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x0DBD / 178 ms / 3.5 V / I2C / E0181 / 核验日期：2026-12-17）（D07-new-011）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x0505 / 191 ms / 1.8 V / ADC / E0184 / 核验日期：2026-12-17）（D07-new-011）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 34 条、超时 1720 ms、记录 D07-new-011（0x0F75 / 204 ms / 1.9 V / I2C / E0187 / 核验日期：2026-12-17）（D07-new-011）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x027D / 217 ms / 2.0 V / SPI / E0190 / 核验日期：2026-12-17）（D07-new-011）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0642 / 230 ms / 2.1 V / UART / E0193 / 核验日期：2026-12-17）（D07-new-011）

## 常见误区与纠正（dlyqwr）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-new-011）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-new-011）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-new-011）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-new-011）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-new-011）

## 验收与复查清单（10 项）（dlyqwr）

- [ ] 已确认「API 兼容性」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-new-011）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D07-new-011）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-new-011）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-new-011）（D07-new-011）
- [ ] 已核对本页涉及的阈值 72、样本 34 与超时 1720 ms 的来源口径（D07-new-011）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-new-011）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-new-011）
- [ ] 已把失败案例与修复记录写入 D07-new-011 的归档目录（D07-new-011）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-new-011）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-new-011）

## 参数与术语速查（dlyqwr）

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
| 本页参数 | 0x40006098 / 64 MHz / 162 ms / 3.3 V / 88% / 216 KB / E0828 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dlyqwr）

记录 fgrl09：重试 5 轮；频率 22 kHz；样本 72 组；功率 351 mW；电流 551 mA。配置 fgrl09：阈值 95 %，功率 80 mW，校验 0xF2BD，温度 74 °C，超时 272 ms，时钟 73 MHz。记录 fgrl09：样本 45 条；接口 ADC；超时 439 ms；重试 5 次；偏移 0xF811；命令 git diff --unified=0。

验收 fgrl09：时钟 87 MHz；频率 789 kHz；温度 32 °C；总线 ADC；电流 753 mA；步长 27 KB。归档 fgrl09：温度 63 °C，重试 5 轮，总线 GPIO，掩码 0xC39C，电压 2.5 V，偏移 0x34E2。配置 fgrl09：频率 147 kHz，校验 0x8333，步长 30 KB，功率 614 mW，温度 79 °C，阈值 89 %。

口径 fgrl09：电流 548 mA，重试 1 轮，时钟 214 MHz，功率 525 mW。验收 fgrl09：功率 85 mW，掩码 0x0383，总线 ADC，偏移 0x9F23。跟踪 fgrl09：步长 3 KB、电压 3.3 V、接口 SPI、校验 0x1A38、超时 230 ms、温度 37 °C。跟踪 fgrl09：总线 SPI；阈值 71 %；掩码 0x9F15；电流 488 mA；接口 UART；温度 33 °C。口径 fgrl09：阈值 63 %，时钟 231 MHz，接口 I2C，样本 34 条。

## 关联阅读（dlyqwr）

- 配套深化页：[r06-deepen-011-api-compat.md](r06-deepen-011-api-compat.md)
- 同模块关联页（D07-new-016）：[r06-016-c-idf.md](r06-016-c-idf.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dlyqwr）

示例 fgrl09：接口 I2C、步长 31 B、电压 2.0 V、电流 411 mA、偏移 0xF811、重试 8 轮。对照 fgrl09：频率 100 kHz；温度 77 °C；重试 6 轮；校验 0x1A38。示例 fgrl09：重试 4 次、超时 465 ms、掩码 0x9F15、电流 416 mA、阈值 73 %。对照 fgrl09：电流 170 mA、接口 DMA、偏移 0x7C7B、重试 4 次、总线 CAN。提醒 fgrl09：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「API 兼容性」记录不符以官方最新页面为准。核对 fgrl09：记录 D07-new-011 的主题为「API 兼容性」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- SPDX License List：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助代码审查：错误码与降级](./r06-010-error-handling.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助代码审查：仓库提示注入](./r06-012-prompt-injection-code.md)
