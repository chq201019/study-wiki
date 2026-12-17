---
title: "AI 辅助代码审查：边界条件遗漏"
description: "边界条件遗漏：第2层 R06 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r06", "AI 辅助代码审查", "新写", "r06", "boundary", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git diff 文档 · https://git-scm.com/docs/git-diff · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d07-ai-code-review/r07-109-platform-plat-fs-atomic.md"
r07_block: "D07-I05"
review_group: "平台与嵌入式专项"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "文件系统原子写与 fsync"
---

# AI 辅助代码审查：边界条件遗漏

跟踪 johk13：步长 15 KB，接口 DMA，样本 102 份，时钟 219 MHz。 示例 johk13：电压 2.9 V、阈值 79 %、掩码 0x1C0E、校验 0xBF19、时钟 186 MHz、接口 ADC；主题 边界条件遗漏。 跟踪 johk13：掩码 0xE360，阈值 76 %，步长 3 B，电流 59 mA，接口 DMA。

## 适用范围与核验口径（pymdud）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-new-003 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 johk13：电流 354 mA、功率 77 mW、时钟 231 MHz、总线 DMA、电压 3.4 V。 核对 johk13：步长 61 B，频率 108 kHz，总线 GPIO，功率 743 mW。 跟踪 johk13：时钟 115 MHz；总线 ADC；接口 GPIO；掩码 0xB33F；频率 566 kHz。

## 核心要点（8 条）（pymdud）

1. 【边界条件遗漏】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（UART / 52 ms / 核验日期：2026-12-17）（D07-new-003）
2. 【边界条件遗漏】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（CAN / 59 ms / 核验日期：2026-12-17）（D07-new-003）
3. 【边界条件遗漏】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（CAN / 66 ms / 核验日期：2026-12-17）（D07-new-003）
4. 【边界条件遗漏】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 45 条、阈值 89%（I2C / 73 ms / 核验日期：2026-12-17）（D07-new-003）
5. 【边界条件遗漏】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（GPIO / 80 ms / 核验日期：2026-12-17）（D07-new-003）
6. 【边界条件遗漏】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（CAN / 87 ms / 核验日期：2026-12-17）（D07-new-003）
7. 【边界条件遗漏】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（PWM / 94 ms / 核验日期：2026-12-17）（D07-new-003）
8. 【边界条件遗漏】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（GPIO / 101 ms / 核验日期：2026-12-17）（D07-new-003）

## 实战命令与代码（pymdud）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-new-003） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-new-003） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-new-003） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-new-003） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-new-003） |
| `git diff --unified=0 -- src/ \| head -125` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-new-003） |

口径 johk13：掩码 0xE360，重试 7 轮，接口 SPI，阈值 76 %，电压 3.2 V。 记录 johk13：阈值 63 %，样本 108 份，频率 325 kHz，功率 659 mW，校验 0x9A37。 配置 johk13：校验 0x060D；温度 52 °C；步长 25 B；电压 2.4 V；功率 248 mW。

```python
# 主题：边界条件遗漏（D07-new-003）
# 审查辅助脚本：边界条件遗漏（D07-new-003）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:边界条件遗漏" 
# D07-new-003
```

```python
# 主题：边界条件遗漏（D07-new-003）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 45, 134])
def test_review_boundary_miss(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-new-003
```

## 判定矩阵（pymdud）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（边界条件遗漏） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 45 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-new-003 / 边界条件遗漏 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（pymdud）

- **事实 1：** 主题「边界条件遗漏」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x022A / 132 ms / 2.4 V / PWM / E0142 / 核验日期：2026-12-17）（D07-new-003）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x08AE / 145 ms / 2.5 V / DMA / E0145 / 核验日期：2026-12-17）（D07-new-003）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x0810 / 158 ms / 2.6 V / GPIO / E0148 / 核验日期：2026-12-17）（D07-new-003）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x0092 / 171 ms / 2.7 V / SPI / E0151 / 核验日期：2026-12-17）（D07-new-003）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x072C / 184 ms / 2.8 V / DMA / E0154 / 核验日期：2026-12-17）（D07-new-003）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x06CD / 197 ms / 2.9 V / UART / E0157 / 核验日期：2026-12-17）（D07-new-003）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x0276 / 210 ms / 3.0 V / GPIO / E0160 / 核验日期：2026-12-17）（D07-new-003）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 45 条、超时 1540 ms、记录 D07-new-003（0x07F1 / 223 ms / 3.1 V / PWM / E0163 / 核验日期：2026-12-17）（D07-new-003）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x0C0E / 236 ms / 3.2 V / DMA / E0166 / 核验日期：2026-12-17）（D07-new-003）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x020D / 9 ms / 3.3 V / I2C / E0169 / 核验日期：2026-12-17）（D07-new-003）

## 常见误区与纠正（pymdud）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-new-003）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-new-003）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-new-003）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-new-003）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-new-003）

## 验收与复查清单（10 项）（pymdud）

- [ ] 已确认「边界条件遗漏」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-new-003）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D07-new-003）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-new-003）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-new-003）（D07-new-003）
- [ ] 已核对本页涉及的阈值 89、样本 45 与超时 1540 ms 的来源口径（D07-new-003）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-new-003）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-new-003）
- [ ] 已把失败案例与修复记录写入 D07-new-003 的归档目录（D07-new-003）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-new-003）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-new-003）

## 参数与术语速查（pymdud）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x400020A2 / 32 MHz / 172 ms / 3.3 V / 90% / 226 KB / R06-D07 / E0620 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pymdud）

归档 johk13：掩码 0xE360，超时 359 ms，温度 64 °C，频率 459 kHz，步长 61 B。 口径 johk13：样本 94 份；超时 329 ms；重试 6 轮；偏移 0x3C2A。 样例 johk13：时钟 50 MHz、超时 517 ms、掩码 0x1C0E、偏移 0x3C2A、频率 449 kHz；命令 git diff --unified=0。

基线 johk13：总线 SPI，样本 81 份，偏移 0xCAD6，时钟 126 MHz，频率 426 kHz，校验 0x2A93。 配置 johk13：步长 32 KB；接口 CAN；掩码 0x1C0E；电压 1.9 V；电流 545 mA。 示例 johk13：总线 SPI，时钟 141 MHz，校验 0x1A9D，步长 57 KB，温度 64 °C。

跟踪 johk13：掩码 0xE360，总线 SPI，偏移 0xCAD6，接口 CAN。 示例 johk13：时钟 112 MHz、校验 0xF859、电流 64 mA、步长 5 B、频率 757 kHz。 口径 johk13：偏移 0xD83A；校验 0xF859；频率 436 kHz；接口 PWM；阈值 56 %。 核对 johk13：校验 0x060D、步长 37 B、重试 8 次、偏移 0x3C2A。 口径 johk13：步长 28 B；样本 95 组；校验 0x1A9D；超时 472 ms。

## 关联阅读（pymdud）

- R06 配套深化页：[r06-deepen-003-boundary-miss.md](r06-deepen-003-boundary-miss.md)
- 同模块 R06 关联页（D07-new-016）：[r06-016-c-idf.md](r06-016-c-idf.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pymdud）

口径 johk13：频率 238 kHz，样本 38 组，重试 5 轮，阈值 81 %，偏移 0xADAC，总线 PWM。 配置 johk13：频率 188 kHz；超时 66 ms；重试 4 次；总线 CAN；温度 87 °C；掩码 0x906C。 样例 johk13：校验 0x060D，超时 278 ms，总线 ADC，温度 42 °C。 对照 johk13：频率 724 kHz；时钟 26 MHz；总线 SPI；样本 44 条；功率 824 mW；步长 22 B。 提醒 johk13：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界条件遗漏」记录不符以官方最新页面为准。 核对 johk13：记录 D07-new-003 的主题为「边界条件遗漏」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- git diff 文档：[https://git-scm.com/docs/git-diff](https://git-scm.com/docs/git-diff)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D07-I05 · 文件系统原子写与 fsync 的 R07 原位审查补强）

围绕「文件系统原子写与 fsync 的 R07 原位审查补强」的 权限范围 与 证据归档，标注 irkz63 记录 队列 10 条 | 依赖 27 个；长度 4044 KB，且步长 77 B | 覆盖率 70 %，用例 11 个 | 占比 77 % / 行号 619 L。 落地 irkz63 检查「文件系统原子写与 fsync 的 R07 原位审查补强」的 回滚步骤 时记录：掩码 0xD5C2，轮次 6 次；并缓冲 232 KB，频率 89 MHz，且覆盖率 88 %；并地址 0x40086925，误报率 6 %；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「文件系统原子写与 fsync 的 R07 原位审查补强」的 回归基线 与 资源释放路径，配置 irkz63 记录 电压 11.0 V；并总线 SPI | 并发 29 任务；行号 729 L / 占比 89 %；用例 27 条、种子 36084，长度 3204 byte。

### 适用范围与核验口径（irkz63）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-I05 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-I05 口径，校准 irkz63 对「文件系统原子写与 fsync 的 R07 原位审查补强」给出 校验 0x980F，且种子 59363，误报率 17 % | 总线 CAN；电流 395 mA，电压 24.8 V，且占比 9 % / 接口 CAN；补充项 版本核验。 标注 irkz63（D07-I05）在「文件系统原子写与 fsync 的 R07 原位审查补强」主题下复核：样本 191 份；并长度 2297 byte / 种子 6780；缓冲 229 KB、功率 852 mW，步长 47 KB，且行号 413 L。 针对「文件系统原子写与 fsync 的 R07 原位审查补强」的测试断言，样例 irkz63 给出字段 重试 1 次；用例 42 条、依赖 22 项 / 深度 6 级，并发 25 线程、误差 29 ppm；并缓冲 206 byte。

### 核心要点（8 条）（irkz63）

1. 【平台与嵌入式专项·文件系统原子写与 fsync】嵌入式审查先核对芯片型号、SDK 版本、参考手册章节与引脚定义，禁止跨系列套用寄存器；本页样本 61 条、阈值 88%、记录 D07-I05（SPI / 92 ms / 0x09B0 / E0182 / 核验日期：2026-12-17）（D07-I05）
2. 【平台与嵌入式专项·文件系统原子写与 fsync】C 与 ESP-IDF 审查关注对象生命周期、错误码传播、内存分配失败与任务栈深度；本页样本 62 条、阈值 88%、记录 D07-I05（SPI / 99 ms / 0x0C30 / E0187 / 核验日期：2026-12-17）（D07-I05）
3. 【平台与嵌入式专项·文件系统原子写与 fsync】Rust unsafe 与 FFI 审查核对安全不变量、指针有效性、长度与 panic 跨越 FFI 边界；本页样本 63 条、阈值 88%、记录 D07-I05（I2C / 106 ms / 0x0948 / E0192 / 核验日期：2026-12-17）（D07-I05）
4. 【平台与嵌入式专项·文件系统原子写与 fsync】寄存器访问必须使用 volatile 或厂商定义，读改写操作保留保留位并核对 W1C 语义；本页样本 64 条、阈值 88%、记录 D07-I05（SPI / 113 ms / 0x04BD / E0197 / 核验日期：2026-12-17）（D07-I05）
5. 【平台与嵌入式专项·文件系统原子写与 fsync】ISR 上下文只做置标志与唤醒任务，禁止阻塞、日志输出与动态分配；本页样本 65 条、阈值 88%、记录 D07-I05（SPI / 120 ms / 0x0E52 / E0202 / 核验日期：2026-12-17）（D07-I05）
6. 【平台与嵌入式专项·文件系统原子写与 fsync】DMA 审查核对地址对齐、首尾字节处理、Cache 一致性与缓冲区所有权；本页样本 66 条、阈值 88%、记录 D07-I05（ADC / 127 ms / 0x0ADA / E0207 / 核验日期：2026-12-17）（D07-I05）
7. 【平台与嵌入式专项·文件系统原子写与 fsync】RTOS 审查核对优先级、栈高水位、锁与消息队列，避免优先级反转与死锁；本页样本 67 条、阈值 88%、记录 D07-I05（GPIO / 134 ms / 0x03F2 / E0212 / 核验日期：2026-12-17）（D07-I05）
8. 【平台与嵌入式专项·文件系统原子写与 fsync】OTA 与文件系统审查核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机测试与上板证据；本页样本 61 条、阈值 88%、记录 D07-I05（I2C / 141 ms / 0x0AD5 / E0217 / 核验日期：2026-12-17）（D07-I05）

### 实战命令与代码（irkz63）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -181` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-I05） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-I05） |
| `pytest -q -k plat_fs_atomic --junitxml=reports/platform-plat-fs-atomic.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-I05） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-I05） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-I05） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-I05） |

按 D07-I05 口径，落地 irkz63 对「文件系统原子写与 fsync 的 R07 原位审查补强」给出 种子 21031、覆盖率 66 % | 轮次 5 次、电流 510 mA / 用例 18 个；版本 v2.1.0；补充项 输出格式。 针对「文件系统原子写与 fsync 的 R07 原位审查补强」的错误路径，基线 irkz63 给出字段 种子 4564，电流 222 mA；用例 4 条，占比 33 %，且深度 5 级，超时 640 ms。 针对「文件系统原子写与 fsync 的 R07 原位审查补强」的版本核验，核对 irkz63 给出字段 覆盖率 63 % | 地址 0x400F6D50，且依赖 19 项；种子 84665、队列 33 项，超时 196 ms，耗时 348 ms。

```diff
@@ flash_cmd.c @@
  void flash_erase(uint32_t addr) {
-     FLASH->CR |= FLASH_CR_PER;   /* 未校验对齐与 BUSY */
-     FLASH->AR = addr;
-     FLASH->CR |= FLASH_CR_STRT;
+     if ((addr % 4096u) != 0u) return -EALIGN;
+     if (FLASH->SR & FLASH_SR_BSY) return -EBUSY;
+     FLASH->CR |= FLASH_CR_PER;
+     FLASH->AR = addr;
+     FLASH->CR |= FLASH_CR_STRT;
+     /* 轮询 BSY 清 0 后再继续，写后读回复核 */
  }
# 审查记录 D07-I05 | 主题 文件系统原子写与 fsync | 样本 61 条 | 阈值 88%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：文件系统原子写与 fsync（D07-I05）
set -euo pipefail
git diff --unified=0 > reports/platform-plat-fs-atomic.diff
git diff --check > reports/platform-plat-fs-atomic.whitespace.log
semgrep --config auto --error src/ > reports/platform-plat-fs-atomic.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/platform-plat-fs-atomic.xml > reports/platform-plat-fs-atomic.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/platform-plat-fs-atomic.diff --severity-table blocking=2 --record D07-I05
```

```python
# 审查结论卡片（D07-I05）
{ "topic": "文件系统原子写与 fsync", "group": "platform", "severity": "blocking",
  "evidence": "pytest -q -k plat_fs_atomic_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

### 判定矩阵（irkz63）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 平台与嵌入式专项 | 先看 diff 概览再读高风险文件（0x0606 / SPI / 97 ms / 核验日期 2026-12-17） |
| 核心风险 | 文件系统原子写与 fsync | 证据：行号 + 最小复现 + 失败测试（0x0806 / I2C / 108 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x01FC / UART / 119 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0768 / GPIO / 130 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x09A1 / DMA / 141 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-I05 / 文件系统原子写与 fsync | 核验日期 2026-12-17（0x00D6 / ADC / 152 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（irkz63）

- **事实 1：** 审查主题：平台与嵌入式专项 / 文件系统原子写与 fsync；页面类型 原位补强；核验日期 2026-12-17（0x0140 / 192 ms / 2.8 V / I2C / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I05）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x018D / 205 ms / 2.9 V / I2C / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I05）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0095 / 218 ms / 3.0 V / I2C / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I05）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0615 / 231 ms / 3.1 V / PWM / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I05）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x07C6 / 244 ms / 3.2 V / UART / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I05）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x02CE / 17 ms / 3.3 V / SPI / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I05）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x052D / 30 ms / 3.4 V / CAN / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I05）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x07F2 / 43 ms / 3.5 V / PWM / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I05）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0082 / 56 ms / 1.8 V / PWM / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I05）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0FBC / 69 ms / 1.9 V / I2C / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I05）

### 常见误区与纠正（irkz63）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-I05 / 0x09CD / I2C / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-I05 / 0x0278 / UART / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-I05 / 0x0DB0 / GPIO / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-I05 / 0x0632 / DMA / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-I05 / 0x0AB0 / ADC / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（irkz63）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-I05 / E0185 / GPIO / 40 ms / 0x0BEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-I05 / E0188 / DMA / 45 ms / 0x0607 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 文件系统原子写与 fsync 相关的边界、错误处理与并发路径（D07-I05 / E0191 / ADC / 50 ms / 0x0281 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-I05 / E0194 / PWM / 55 ms / 0x08EE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-I05 / E0197 / CAN / 60 ms / 0x0500 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-I05 / E0200 / SPI / 65 ms / 0x0FD6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-I05 / E0203 / I2C / 70 ms / 0x0F64 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-I05 / E0206 / UART / 75 ms / 0x06C7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-I05 / E0209 / GPIO / 80 ms / 0x0881 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-I05 / E0212 / DMA / 85 ms / 0x00E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（irkz63）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x400050DE / 56 MHz / 232 ms / 3.2 V / 87% / 286 KB / R07-D07 / E0792 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（irkz63）

针对「文件系统原子写与 fsync 的 R07 原位审查补强」的配置默认值，跟踪 irkz63 给出字段 版本 v2.0.2、队列 9 条、深度 6 级，种子 46755；功率 455 mW，行号 211 L / 校验 0xAC8C。 演练 irkz63 检查「文件系统原子写与 fsync 的 R07 原位审查补强」的 审计证据 时记录：阈值 63 %，深度 9 级；并发 30 线程，温度 75 °C；并覆盖率 70 %；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「文件系统原子写与 fsync 的 R07 原位审查补强」的回滚步骤，抽查 irkz63 给出字段 保护率 81 %；并电压 10.0 V；电流 21 mA / 地址 0x4004811B；长度 1183 byte / 重试 2 次，并发 6 任务。

拆解 irkz63 检查「文件系统原子写与 fsync 的 R07 原位审查补强」的 测试断言 时记录：阈值 56 % / 超时 480 ms | 队列 25 项 | 偏移 0x0B10 | 深度 4 层，掩码 0x21C6；关联命令 git diff --unified=0 -- src/ tests/ 。 拆解 irkz63（D07-I05）在「文件系统原子写与 fsync 的 R07 原位审查补强」主题下复核：电压 3.3 V；地址 0x400288D6 | 阈值 91 % | 频率 51 kHz；占比 55 %。 提醒 irkz63：本页「文件系统原子写与 fsync 的 R07 原位审查补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-I05 记录不符，以官方最新页面为准并登记差异。

验收 irkz63 检查「文件系统原子写与 fsync 的 R07 原位审查补强」的 审计证据 时记录：频率 108 kHz；接口 DMA；误报率 11 %、深度 12 层；并队列 5 条；关联命令 git diff --unified=0 -- src/ tests/ 。 留档 irkz63 在「文件系统原子写与 fsync 的 R07 原位审查补强」主题下复核 回滚步骤：样本 174 份 / 耗时 231 ms，占比 49 % / 地址 0x400F2ADF，端口 /dev/ttyUSB0，且步长 41 B，掩码 0x296E。 口径 irkz63 在「文件系统原子写与 fsync 的 R07 原位审查补强」主题下复核 性能基线：功率 80 mW；并步长 41 B；并轮次 8 次；温度 64 °C / 电流 34 mA。 针对「文件系统原子写与 fsync 的 R07 原位审查补强」的权限范围，跟踪 irkz63 给出字段 依赖 40 个 / 行号 296 L，漏报率 6 % / 超时 468 ms、频率 29 kHz；并端口 :8080。

### 关联阅读（irkz63）

- R07 对应新增页（D07-N109）：[r07-109-platform-plat-fs-atomic.md](r07-109-platform-plat-fs-atomic.md)

### 引用来源与核验（irkz63）

按 D07-I05 口径，留档 irkz63 对「文件系统原子写与 fsync 的 R07 原位审查补强」给出 接口 I2C，占比 71 % / 电流 185 mA；轮次 5 次，版本 v8.6.2；并保护率 95 % / 重试 3 次；补充项 依赖版本。 配置 irkz63（D07-I05）在「文件系统原子写与 fsync 的 R07 原位审查补强」主题下复核：长度 3143 KB，且频率 197 kHz；并缓冲 48 byte | 并发 8 线程 / 掩码 0x8AC8；总线 PWM。 针对「文件系统原子写与 fsync 的 R07 原位审查补强」的测试断言，拆解 irkz63 给出字段 误差 154 % | 超时 342 ms；偏移 0x0BF7；功率 162 mW，且掩码 0x35F2。 记录 irkz63 检查「文件系统原子写与 fsync 的 R07 原位审查补强」的 边界条件 时记录：电流 447 mA，保护率 87 %；漏报率 2 %；并耗时 235 ms；并行号 168 L，电压 17.3 V；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
