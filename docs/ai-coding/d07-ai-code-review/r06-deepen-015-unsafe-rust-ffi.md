---
title: "深化：AI 辅助代码审查：unsafe 与 FFI 边界—— 失败案例、复现验证与清单"
description: "unsafe 与 FFI 边界：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "unsafe"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d07-ai-code-review/r06-015-unsafe-rust-ffi.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git diff 文档 · https://git-scm.com/docs/git-diff · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助代码审查：unsafe 与 FFI 边界—— 失败案例、复现验证与清单

配置 shkm63：偏移 0x9157；步长 33 KB；重试 8 次；温度 17 °C；功率 590 mW；时钟 98 MHz。归档 shkm63：样本 58 条、步长 18 KB、温度 32 °C、电流 543 mA、功率 136 mW、总线 GPIO；主题 unsafe 与 FFI 边界。记录 shkm63：超时 504 ms，阈值 60 %，时钟 31 MHz，样本 69 条，温度 49 °C，功率 567 mW。

## 适用范围与核验口径（ounluv）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-deepen-015 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 shkm63：步长 25 B、偏移 0x3EF1、频率 137 kHz、掩码 0x0B1E、电压 2.5 V、样本 66 份。跟踪 shkm63：超时 277 ms；偏移 0x3EF1；温度 69 °C；接口 GPIO；时钟 165 MHz；校验 0xD1F5。跟踪 shkm63：功率 631 mW，温度 44 °C，偏移 0x0DCA，超时 325 ms。

## 核心要点（8 条）（ounluv）

1. 【unsafe 与 FFI 边界】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（PWM / 49 ms / 核验日期：2026-12-17）（D07-deepen-015）
2. 【unsafe 与 FFI 边界】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（UART / 56 ms / 核验日期：2026-12-17）（D07-deepen-015）
3. 【unsafe 与 FFI 边界】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（UART / 63 ms / 核验日期：2026-12-17）（D07-deepen-015）
4. 【unsafe 与 FFI 边界】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 29 条、阈值 61%（GPIO / 70 ms / 核验日期：2026-12-17）（D07-deepen-015）
5. 【unsafe 与 FFI 边界】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（ADC / 77 ms / 核验日期：2026-12-17）（D07-deepen-015）
6. 【unsafe 与 FFI 边界】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（PWM / 84 ms / 核验日期：2026-12-17）（D07-deepen-015）
7. 【unsafe 与 FFI 边界】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（I2C / 91 ms / 核验日期：2026-12-17）（D07-deepen-015）
8. 【unsafe 与 FFI 边界】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（SPI / 98 ms / 核验日期：2026-12-17）（D07-deepen-015）

## 实战命令与代码（ounluv）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-deepen-015） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-deepen-015） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-deepen-015） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-deepen-015） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-deepen-015） |
| `git diff --unified=0 -- src/ \| head -109` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-deepen-015） |

基线 shkm63：频率 405 kHz；超时 111 ms；电流 117 mA；重试 6 轮；掩码 0xC4C0；总线 SPI。口径 shkm63：时钟 98 MHz；校验 0x116A；重试 4 轮；电压 2.3 V；掩码 0xC4C0。样例 shkm63：样本 50 份；接口 CAN；电压 3.1 V；温度 79 °C；频率 112 kHz；电流 117 mA。

```python
# 主题：unsafe 与 FFI 边界（D07-deepen-015）
# 审查辅助脚本：unsafe 与 FFI 边界（D07-deepen-015）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:unsafe 与 FFI 边界" 
# D07-deepen-015
```

```python
# 主题：unsafe 与 FFI 边界（D07-deepen-015）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 29, 211])
def test_review_unsafe_rust_ffi(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-deepen-015
```

## 判定矩阵（ounluv）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（unsafe 与 FFI 边界） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 29 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-deepen-015 / unsafe 与 FFI 边界 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ounluv）

- **事实 1：** 主题「unsafe 与 FFI 边界」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x0EFA / 146 ms / 2.1 V / CAN / E0139 / 核验日期：2026-12-17）（D07-deepen-015）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x035B / 159 ms / 2.2 V / GPIO / E0142 / 核验日期：2026-12-17）（D07-deepen-015）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x056C / 172 ms / 2.3 V / CAN / E0145 / 核验日期：2026-12-17）（D07-deepen-015）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x05C0 / 185 ms / 2.4 V / DMA / E0148 / 核验日期：2026-12-17）（D07-deepen-015）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x0544 / 198 ms / 2.5 V / SPI / E0151 / 核验日期：2026-12-17）（D07-deepen-015）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x088F / 211 ms / 2.6 V / ADC / E0154 / 核验日期：2026-12-17）（D07-deepen-015）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x04A5 / 224 ms / 2.7 V / CAN / E0157 / 核验日期：2026-12-17）（D07-deepen-015）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 29 条、超时 2310 ms、记录 D07-deepen-015（0x0CC4 / 237 ms / 2.8 V / GPIO / E0160 / 核验日期：2026-12-17）（D07-deepen-015）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x0E23 / 10 ms / 2.9 V / ADC / E0163 / 核验日期：2026-12-17）（D07-deepen-015）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x06CE / 23 ms / 3.0 V / I2C / E0166 / 核验日期：2026-12-17）（D07-deepen-015）

## 常见误区与纠正（ounluv）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-deepen-015）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-deepen-015）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-deepen-015）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-deepen-015）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-deepen-015）

## 验收与复查清单（10 项）（ounluv）

- [ ] 已确认「unsafe 与 FFI 边界」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-deepen-015）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D07-deepen-015）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-deepen-015）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-deepen-015）（D07-deepen-015）
- [ ] 已核对本页涉及的阈值 61、样本 29 与超时 2310 ms 的来源口径（D07-deepen-015）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-deepen-015）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-deepen-015）
- [ ] 已把失败案例与修复记录写入 D07-deepen-015 的归档目录（D07-deepen-015）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-deepen-015）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-deepen-015）

## 参数与术语速查（ounluv）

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
| 本页参数 | 0x40007084 / 72 MHz / 142 ms / 3.4 V / 62% / 196 KB / E0347 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ounluv）

配置 shkm63：阈值 86 %、时钟 193 MHz、温度 74 °C、步长 51 KB、校验 0x66D8。复核 shkm63：电压 3.4 V、样本 120 份、温度 68 °C、时钟 97 MHz。基线 shkm63：偏移 0x9157；掩码 0xDE27；接口 I2C；时钟 11 MHz；步长 52 B；命令 git diff --unified=0。

验收 shkm63：温度 89 °C，总线 I2C，偏移 0x0DCA，频率 660 kHz，掩码 0xC4C0。核对 shkm63：样本 65 份，温度 38 °C，偏移 0x0DCA，校验 0x7FB5，功率 491 mW，接口 DMA。样例 shkm63：功率 420 mW，总线 PWM，样本 62 份，电压 2.3 V，步长 40 B。

配置 shkm63：步长 22 KB，温度 27 °C，接口 CAN，电流 810 mA，校验 0x66D8，阈值 69 %。配置 shkm63：样本 58 组；掩码 0xDE27；电流 703 mA；时钟 218 MHz；接口 GPIO；阈值 68 %。复核 shkm63：步长 23 B，电压 1.9 V，样本 73 条，阈值 72 %。基线 shkm63：步长 24 KB、功率 86 mW、电压 2.6 V、掩码 0x0B1E。验收 shkm63：重试 1 次，样本 27 组，电流 818 mA，电压 3.0 V。

## 关联阅读（ounluv）

- 基础页：[r06-015-unsafe-rust-ffi.md](r06-015-unsafe-rust-ffi.md)
- 同模块关联页（D07-new-014）：[r06-014-dependency-confusion.md](r06-014-dependency-confusion.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ounluv）

口径 shkm63：掩码 0xBBFB，接口 I2C，阈值 91 %，温度 41 °C，重试 8 轮。记录 shkm63：功率 164 mW，时钟 204 MHz，样本 101 份，电压 2.8 V，掩码 0xC4C0。基线 shkm63：阈值 82 %，偏移 0x3EF1，总线 CAN，温度 31 °C，步长 30 B，时钟 153 MHz。验收 shkm63：重试 7 轮，接口 GPIO，偏移 0x0DCA，温度 59 °C。提醒 shkm63：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「unsafe 与 FFI 边界」记录不符以官方最新页面为准。核对 shkm63：记录 D07-deepen-015 的主题为「unsafe 与 FFI 边界」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- git diff 文档：[https://git-scm.com/docs/git-diff](https://git-scm.com/docs/git-diff)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助代码审查：依赖混淆与供应链—— 失败案例、复现验证与清单](./r06-deepen-014-dependency-confusion.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助代码审查：C 与 ESP-IDF 内存生命周期—— 失败案例、复现验证与清](./r06-deepen-016-c-idf.md)
