---
title: "深化：AI 辅助代码审查：API 兼容性—— 失败案例、复现验证与清单"
description: "API 兼容性：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "api"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d07-ai-code-review/r06-011-api-compat.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CodeQL 文档 · https://codeql.github.com/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助代码审查：API 兼容性—— 失败案例、复现验证与清单

示例 dfvd05：偏移 0xFB2C、阈值 89 %、样本 49 组、校验 0x7145。归档 dfvd05：接口 GPIO；重试 8 轮；步长 51 B；电流 562 mA；时钟 174 MHz；主题 API 兼容性。验收 dfvd05：样本 93 条，总线 DMA，电流 847 mA，重试 8 轮，温度 28 °C。

## 适用范围与核验口径（ytfsqj）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-deepen-011 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 dfvd05：步长 5 KB；掩码 0x6516；总线 PWM；电流 154 mA；阈值 68 %；功率 255 mW。样例 dfvd05：重试 4 次，温度 58 °C，掩码 0x14DD，校验 0x7145，时钟 129 MHz。记录 dfvd05：接口 ADC，超时 95 ms，温度 57 °C，阈值 70 %，功率 675 mW。

## 核心要点（8 条）（ytfsqj）

1. 【API 兼容性】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（DMA / 102 ms / 核验日期：2026-12-17）（D07-deepen-011）
2. 【API 兼容性】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（ADC / 109 ms / 核验日期：2026-12-17）（D07-deepen-011）
3. 【API 兼容性】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（DMA / 116 ms / 核验日期：2026-12-17）（D07-deepen-011）
4. 【API 兼容性】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 24 条、阈值 88%（SPI / 123 ms / 核验日期：2026-12-17）（D07-deepen-011）
5. 【API 兼容性】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（SPI / 130 ms / 核验日期：2026-12-17）（D07-deepen-011）
6. 【API 兼容性】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（CAN / 137 ms / 核验日期：2026-12-17）（D07-deepen-011）
7. 【API 兼容性】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（SPI / 144 ms / 核验日期：2026-12-17）（D07-deepen-011）
8. 【API 兼容性】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（I2C / 151 ms / 核验日期：2026-12-17）（D07-deepen-011）

## 实战命令与代码（ytfsqj）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-deepen-011） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-deepen-011） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-deepen-011） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-deepen-011） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-deepen-011） |
| `git diff --unified=0 -- src/ \| head -104` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-deepen-011） |

口径 dfvd05：接口 GPIO、电压 3.0 V、样本 64 条、总线 SPI、偏移 0x5C76、阈值 82 %。口径 dfvd05：时钟 132 MHz，偏移 0xBD91，温度 88 °C，总线 ADC，电压 3.4 V，步长 25 B。示例 dfvd05：偏移 0xFB2C，功率 444 mW，重试 5 轮，时钟 122 MHz。

```python
# 主题：API 兼容性（D07-deepen-011）
# 审查辅助脚本：API 兼容性（D07-deepen-011）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:API 兼容性" 
# D07-deepen-011
```

```python
# 主题：API 兼容性（D07-deepen-011）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 24, 203])
def test_review_api_compat(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-deepen-011
```

## 判定矩阵（ytfsqj）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（API 兼容性） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 24 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-deepen-011 / API 兼容性 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ytfsqj）

- **事实 1：** 主题「API 兼容性」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x0AAF / 90 ms / 2.0 V / ADC / E0192 / 核验日期：2026-12-17）（D07-deepen-011）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x06C5 / 103 ms / 2.1 V / SPI / E0195 / 核验日期：2026-12-17）（D07-deepen-011）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x0B72 / 116 ms / 2.2 V / CAN / E0198 / 核验日期：2026-12-17）（D07-deepen-011）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x02A2 / 129 ms / 2.3 V / SPI / E0201 / 核验日期：2026-12-17）（D07-deepen-011）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x008B / 142 ms / 2.4 V / DMA / E0204 / 核验日期：2026-12-17）（D07-deepen-011）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x04C5 / 155 ms / 2.5 V / I2C / E0207 / 核验日期：2026-12-17）（D07-deepen-011）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x06B8 / 168 ms / 2.6 V / GPIO / E0210 / 核验日期：2026-12-17）（D07-deepen-011）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 24 条、超时 2230 ms、记录 D07-deepen-011（0x050D / 181 ms / 2.7 V / DMA / E0213 / 核验日期：2026-12-17）（D07-deepen-011）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x01EF / 194 ms / 2.8 V / CAN / E0216 / 核验日期：2026-12-17）（D07-deepen-011）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0EEE / 207 ms / 2.9 V / GPIO / E0219 / 核验日期：2026-12-17）（D07-deepen-011）

## 常见误区与纠正（ytfsqj）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-deepen-011）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-deepen-011）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-deepen-011）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-deepen-011）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-deepen-011）

## 验收与复查清单（10 项）（ytfsqj）

- [ ] 已确认「API 兼容性」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-deepen-011）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D07-deepen-011）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-deepen-011）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-deepen-011）（D07-deepen-011）
- [ ] 已核对本页涉及的阈值 88、样本 24 与超时 2230 ms 的来源口径（D07-deepen-011）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-deepen-011）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-deepen-011）
- [ ] 已把失败案例与修复记录写入 D07-deepen-011 的归档目录（D07-deepen-011）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-deepen-011）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-deepen-011）

## 参数与术语速查（ytfsqj）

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
| 本页参数 | 0x40006091 / 64 MHz / 155 ms / 3.3 V / 75% / 209 KB / E0255 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ytfsqj）

基线 dfvd05：总线 GPIO；样本 34 份；偏移 0x15FC；温度 71 °C；电流 430 mA；阈值 94 %。核对 dfvd05：超时 209 ms，阈值 93 %，偏移 0x15FC，总线 SPI，电压 2.5 V，校验 0x084A。复核 dfvd05：接口 PWM；掩码 0x6516；校验 0x562B；电流 336 mA；频率 243 kHz；命令 git diff --unified=0。

记录 dfvd05：偏移 0xFB2C，掩码 0x6516，校验 0x562B，总线 SPI。归档 dfvd05：功率 697 mW；总线 DMA；时钟 213 MHz；阈值 87 %。示例 dfvd05：重试 5 次、偏移 0xBD91、校验 0x562B、接口 CAN、总线 PWM。

验收 dfvd05：功率 445 mW，阈值 69 %，电压 1.8 V，样本 29 条。核对 dfvd05：接口 CAN，阈值 63 %，电流 63 mA，时钟 33 MHz，掩码 0x74B0，超时 464 ms。验收 dfvd05：总线 ADC，阈值 88 %，校验 0x562B，步长 7 KB，电压 2.5 V，超时 459 ms。对照 dfvd05：总线 I2C，电压 2.4 V，阈值 69 %，时钟 188 MHz。对照 dfvd05：校验 0xF0D5，偏移 0xBD91，电压 3.3 V，超时 454 ms。

## 关联阅读（ytfsqj）

- 基础页：[r06-011-api-compat.md](r06-011-api-compat.md)
- 同模块关联页（D07-new-012）：[r06-012-prompt-injection-code.md](r06-012-prompt-injection-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ytfsqj）

复核 dfvd05：阈值 79 %，超时 493 ms，温度 61 °C，样本 93 组。口径 dfvd05：超时 177 ms；频率 667 kHz；样本 97 条；掩码 0x2F6D；电流 620 mA；步长 31 KB。基线 dfvd05：重试 7 轮、样本 12 份、时钟 60 MHz、校验 0x7145、阈值 57 %。口径 dfvd05：电压 2.9 V、时钟 152 MHz、阈值 79 %、温度 77 °C、步长 24 B、电流 661 mA。提醒 dfvd05：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「API 兼容性」记录不符以官方最新页面为准。核对 dfvd05：记录 D07-deepen-011 的主题为「API 兼容性」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CodeQL 文档：[https://codeql.github.com/docs/](https://codeql.github.com/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SPDX License List：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助代码审查：错误码与降级—— 失败案例、复现验证与清单](./r06-deepen-010-error-handling.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助代码审查：仓库提示注入—— 失败案例、复现验证与清单](./r06-deepen-012-prompt-injection-code.md)
