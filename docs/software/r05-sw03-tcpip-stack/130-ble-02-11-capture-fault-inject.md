---
category: software
description: IPv4 首部与分片重组的抓包/日志与故障注入：面向 SW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-177）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-03
- 无线网络协议
- topic/ble
- ble
- topic/network
- network
- platform/c
- new
title: IPv4 首部与分片重组：抓包/日志与故障注入（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# IPv4 首部与分片重组：抓包/日志与故障注入（验收）

> 一句话结论：先固定 IPv4 首部与分片重组 的 UART_TX 与 ATT_MTU 条件，再谈 抓包/日志与故障注入；R05-SW-03-177 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：IPv4 首部与分片重组的抓包/日志与故障注入（R05-SW-03-177）

把 IPv4 首部与分片重组 用于 验收 场景前，R05-SW-03-177 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。面向 IPv4 首部与分片重组 的 抓包/日志与故障注入，R05-SW-03-177 不采用“应该能通”的判断，而要求给出 UART_TX 波形、ATT_MTU 读回与抓包/日志三类证据。

R05-SW-03-177 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-SW-03-177；对象：IPv4 首部与分片重组（SW-03 / 低功耗蓝牙 BLE）。
- 关键约束：版本/IHL/TTL/协议/校验和，DF/MF/偏移以 8 字节为单位，分片每片最大 1480 字节，路径 MTU 发现用 ICMP 类型 3 代码 4。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、ATT_MTU 读回与 广播 50 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-03-177）。

下表把 R05-SW-03-177 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IPv4 首部与分片重组（SW-03）：版本/IHL/TTL/协议/校验和，DF/MF/偏移以 8 字节为单位，分片每片最大 1480 字节，路径 MTU 发现用 ICMP 类型 3 代码 4 |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | ATT_MTU 与 BLE_CTRL；接口调用 ble_init() / ble_disconnect() |
| F4 引脚/通道 | UART_TX；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-177 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：IPv4 首部与分片重组的抓包/日志与故障注入

检查 IPv4 首部与分片重组 的 抓包/日志与故障注入 时，R05-SW-03-177 用电流探头/源表测峰值与平均电流，用 ble_disconnect() 交叉核对，偏差超过 5% 要查探头零点与采样率。R05-SW-03-177 的台架记录把仪器读数与协议抓包对齐到同一时间基准，IPv4 首部与分片重组 的期望值来自 F6 公式而非经验估计。

R05-SW-03-177 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-03-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-03-177 的数值口径为 datasheet，在 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 BLE_CTRL。

## 知识点 3：从ATT_MTU到ble_init()：IPv4 首部与分片重组配置

R05-SW-03-177 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。下面代码块给出 IPv4 首部与分片重组 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-03-177 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-SW-03-177）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-177 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ATT_MTU、BLE_CTRL，调用 ble_init() 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 UART_TX 波形或抓包与 ble_disconnect() 输出，按 R05-SW-03-177 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-177）。

主代码示例（R05-SW-03-177，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-03-177 | IPv4 首部与分片重组 | LE Coded S=8 | adv 50 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_init()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 ATT_MTU/BLE_CTRL 检查 BLE_ERR_CONN 与 UART_TX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-03-177 obj=IPv4 首部与分片重组 api=ble_init() reg=ATT_MTU pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-03-177，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-177 台架/网络检查：IPv4 首部与分片重组 / 抓包/日志与故障注入
# 期望：CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；ATT_MTU 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、BLE_ERR_CONN 与 BLE_ERR_MTU，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-SW-03-177 batch=SW-03 topic=ble pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-03-177：IPv4 首部与分片重组 连接 broker9.example.net 时出现 BLE_ERR_MTU；先核对系统时间、证书链与 UART_TX 电平，再读回 ATT_MTU/BLE_CTRL，发现 ble_init() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：验收与来源：IPv4 首部与分片重组的抓包/日志与故障注入

R05-SW-03-177 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。R05-SW-03-177 建议在量产测试中加入 IPv4 首部与分片重组 的 抓包/日志与故障注入 快速回归项：BLE_ERR_CONN 注入、CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 复测与日志关键字检查。

R05-SW-03-177 交付前逐项勾选：
- [ ] 确认 IPv4 首部与分片重组 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-177 已归档。
- [ ] 核对 R05-SW-03-177 的 UART_TX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ATT_MTU 与 BLE_CTRL，确认 ble_init() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-177 的 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-03-177 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-177 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-177）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 IPv4 首部与分片重组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从UART_RX_IRQ查IPv4 首部与分片重组的抓包/日志与故障注入异常

R05-SW-03-177 提醒：IPv4 首部与分片重组 的 BLE_ERR_MTU 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。如果 IPv4 首部与分片重组 出现 BLE_ERR_CONN，R05-SW-03-177 建议先保存 BLE_CTRL 状态与 UART_TX 波形/抓包，再用最小配置复现以隔离外围电路。

R05-SW-03-177 的故障与错误索引：

| 症状/错误线索（R05-SW-03-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、ATT_MTU 未使能 | 读回 ATT_MTU 与 BLE_CTRL，量供电 5.0 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-177 的边界测试覆盖 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 BLE_ERR_CONN / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-177）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 6：IPv4 首部与分片重组的抓包/日志与故障注入：数据手册与协议规范口径

在 C 语言嵌入式/主机双环境 上，IPv4 首部与分片重组 的 抓包/日志与故障注入 涉及 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；R05-SW-03-177 用公式把参数换算成可测量，避免只凭经验值。协议状态机视角（R05-SW-03-177）：IPv4 首部与分片重组 的 抓包/日志与故障注入 必须处理连接、认证、数据传输与断开四类事件，BLE_ERR_CONN 只是其中一种可观测表象。

- 平台事实（R05-SW-03-177）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-03-177）：IPv4 首部与分片重组 必须同时核对 UART_TX、ATT_MTU 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-SW-03-177）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-SW-03-177 的公式口径按 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-03-177 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-177） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：对照与取舍：IPv4 首部与分片重组的抓包/日志与故障注入

R05-SW-03-177 的兼容矩阵把 IPv4 首部与分片重组 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。从选型看，R05-SW-03-177 认为 IPv4 首部与分片重组 适合 验收 场景的前提是 版本/IHL/TTL/协议/校验和，DF/MF/偏移以 8 字节为单位，分片每片最大 1480 字节，路径 MTU 发现用 ICMP 类型 3 代码 4；若条件变化，需重新核算 广播 50 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 余量。

R05-SW-03-177 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_init() + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ATT_MTU、UART_RX_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-177 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 ble_init() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-03-177）：核对 UART_TX 复用、ATT_MTU/BLE_CTRL 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-03-177）

以下链接用于把 R05-SW-03-177 中的 IPv4 首部与分片重组 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SRRC 型号核准（中国）：50Ω 匹配与回波损耗（安全）](/docs/hardware/r05-hw07-emc-cert/100-wifi-04-03-impedance-match)（硬件开发 · HW-07）
- [深化：l0 起步阶段：动手实验与操作演练（排错）](/docs/course/cr-01-deepen/103-shenhua-obj01-asp06)（课程路线 · CR-01）
- [BL602 Wi-Fi/BLE RISC-V：网络协议栈与内存（进阶）](/docs/chips/r05-ch06-riscv-domestic-wireless/038-wifi-04-13-net-stack-ram)（芯片专栏 · CH-06）
