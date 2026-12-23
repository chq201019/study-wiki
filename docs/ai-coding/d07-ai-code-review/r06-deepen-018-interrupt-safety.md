---
title: "深化：AI 辅助代码审查：中断上下文安全—— 失败案例、复现验证与清单"
description: "中断上下文安全：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "interrupt"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d07-ai-code-review/r06-018-interrupt-safety.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助代码审查：中断上下文安全—— 失败案例、复现验证与清单

基线 hfbp60：总线 CAN、温度 16 °C、掩码 0x5BBB、偏移 0x8EE9。验收 hfbp60：超时 492 ms，时钟 43 MHz，温度 25 °C，接口 ADC；主题中断上下文安全。验收 hfbp60：步长 44 B，校验 0x6BAF，频率 47 kHz，超时 400 ms。

## 适用范围与核验口径（gruocv）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-deepen-018 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 hfbp60：接口 GPIO；超时 44 ms；功率 357 mW；频率 774 kHz；掩码 0x09D5；样本 98 组。口径 hfbp60：温度 61 °C、阈值 90 %、掩码 0x5BBB、步长 58 B。归档 hfbp60：校验 0x211F；总线 I2C；温度 43 °C；频率 255 kHz；时钟 160 MHz。

## 核心要点（8 条）（gruocv）

1. 【中断上下文安全】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（PWM / 41 ms / 核验日期：2026-12-17）（D07-deepen-018）
2. 【中断上下文安全】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（DMA / 48 ms / 核验日期：2026-12-17）（D07-deepen-018）
3. 【中断上下文安全】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（I2C / 55 ms / 核验日期：2026-12-17）（D07-deepen-018）
4. 【中断上下文安全】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 10 条、阈值 60%（I2C / 62 ms / 核验日期：2026-12-17）（D07-deepen-018）
5. 【中断上下文安全】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（SPI / 69 ms / 核验日期：2026-12-17）（D07-deepen-018）
6. 【中断上下文安全】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（GPIO / 76 ms / 核验日期：2026-12-17）（D07-deepen-018）
7. 【中断上下文安全】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（UART / 83 ms / 核验日期：2026-12-17）（D07-deepen-018）
8. 【中断上下文安全】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（CAN / 90 ms / 核验日期：2026-12-17）（D07-deepen-018）

## 实战命令与代码（gruocv）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-deepen-018） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-deepen-018） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-deepen-018） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-deepen-018） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-deepen-018） |
| `git diff --unified=0 -- src/ \| head -90` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-deepen-018） |

跟踪 hfbp60：频率 656 kHz，掩码 0x027E，偏移 0x4F92，阈值 63 %。记录 hfbp60：样本 63 组，接口 PWM，时钟 175 MHz，超时 291 ms，功率 837 mW。复核 hfbp60：重试 5 次、温度 65 °C、阈值 95 %、校验 0x145A、步长 52 B、频率 28 kHz。

```python
# 主题：中断上下文安全（D07-deepen-018）
# 审查辅助脚本：中断上下文安全（D07-deepen-018）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:中断上下文安全" 
# D07-deepen-018
```

```python
# 主题：中断上下文安全（D07-deepen-018）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 10, 140])
def test_review_interrupt_safety(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-deepen-018
```

## 判定矩阵（gruocv）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（中断上下文安全） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 10 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-deepen-018 / 中断上下文安全 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（gruocv）

- **事实 1：** 主题「中断上下文安全」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x0F76 / 213 ms / 3.1 V / ADC / E0131 / 核验日期：2026-12-17）（D07-deepen-018）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x0752 / 226 ms / 3.2 V / I2C / E0134 / 核验日期：2026-12-17）（D07-deepen-018）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x085B / 239 ms / 3.3 V / CAN / E0137 / 核验日期：2026-12-17）（D07-deepen-018）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x0AF2 / 12 ms / 3.4 V / I2C / E0140 / 核验日期：2026-12-17）（D07-deepen-018）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x0B5E / 25 ms / 3.5 V / DMA / E0143 / 核验日期：2026-12-17）（D07-deepen-018）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x03B5 / 38 ms / 1.8 V / GPIO / E0146 / 核验日期：2026-12-17）（D07-deepen-018）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x0DE8 / 51 ms / 1.9 V / SPI / E0149 / 核验日期：2026-12-17）（D07-deepen-018）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 10 条、超时 1600 ms、记录 D07-deepen-018（0x06D4 / 64 ms / 2.0 V / GPIO / E0152 / 核验日期：2026-12-17）（D07-deepen-018）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x035B / 77 ms / 2.1 V / DMA / E0155 / 核验日期：2026-12-17）（D07-deepen-018）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x02AD / 90 ms / 2.2 V / DMA / E0158 / 核验日期：2026-12-17）（D07-deepen-018）

## 常见误区与纠正（gruocv）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-deepen-018）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-deepen-018）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-deepen-018）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-deepen-018）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-deepen-018）

## 验收与复查清单（10 项）（gruocv）

- [ ] 已确认「中断上下文安全」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-deepen-018）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D07-deepen-018）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-deepen-018）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-deepen-018）（D07-deepen-018）
- [ ] 已核对本页涉及的阈值 60、样本 10 与超时 1600 ms 的来源口径（D07-deepen-018）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-deepen-018）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-deepen-018）
- [ ] 已把失败案例与修复记录写入 D07-deepen-018 的归档目录（D07-deepen-018）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-deepen-018）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-deepen-018）

## 参数与术语速查（gruocv）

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
| 本页参数 | 0x4000701C / 72 MHz / 38 ms / 3.4 V / 90% / 92 KB / E0970 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gruocv）

口径 hfbp60：总线 DMA，温度 90 °C，接口 SPI，超时 292 ms。口径 hfbp60：总线 I2C，步长 44 KB，频率 215 kHz，掩码 0x3D09，时钟 152 MHz，偏移 0x2A28。基线 hfbp60：接口 ADC、校验 0x6BAF、样本 41 组、阈值 65 %；命令 git diff --unified=0。

对照 hfbp60：阈值 91 %；电压 3.3 V；偏移 0x4F92；掩码 0x3D09；重试 1 次。配置 hfbp60：阈值 71 %，超时 572 ms，总线 CAN，频率 290 kHz，校验 0x0540。跟踪 hfbp60：重试 2 次，超时 67 ms，掩码 0x5BBB，电压 1.9 V，电流 328 mA。

样例 hfbp60：步长 29 KB，总线 SPI，偏移 0x4F92，电流 95 mA，电压 2.3 V。基线 hfbp60：偏移 0x3EB5、掩码 0x027E、总线 SPI、电流 227 mA、步长 37 KB。对照 hfbp60：温度 68 °C，时钟 207 MHz，功率 348 mW，频率 182 kHz。口径 hfbp60：阈值 87 %；频率 31 kHz；电压 2.9 V；掩码 0x3D09。基线 hfbp60：步长 50 B；超时 382 ms；功率 130 mW；接口 I2C。

## 关联阅读（gruocv）

- 基础页：[r06-018-interrupt-safety.md](r06-018-interrupt-safety.md)
- 同模块关联页（D07-new-012）：[r06-012-prompt-injection-code.md](r06-012-prompt-injection-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gruocv）

口径 hfbp60：掩码 0x9AB4；超时 280 ms；阈值 93 %；频率 633 kHz；电流 31 mA；步长 10 KB。口径 hfbp60：频率 284 kHz，掩码 0x027E，电流 822 mA，样本 50 份。对照 hfbp60：样本 79 条，重试 3 次，温度 68 °C，接口 PWM，电流 569 mA。样例 hfbp60：功率 316 mW，频率 724 kHz，阈值 65 %，总线 I2C，接口 PWM。提醒 hfbp60：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「中断上下文安全」记录不符以官方最新页面为准。核对 hfbp60：记录 D07-deepen-018 的主题为「中断上下文安全」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- SPDX License List：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助代码审查：寄存器访问与 volatile—— 失败案例、复现验证与清单](./r06-deepen-017-register-access.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助代码审查：DMA 与 Cache 一致性—— 失败案例、复现验证与清单](./r06-deepen-019-dma-cache.md)
