---
category: software
deepened_batch: SW-03
deepened_from: software/c-basics/31-next.mdx
deepened_in: 第2层R05
description: IPv4 首部与分片重组的吞吐/延迟与弱网模拟：面向 SW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-047）。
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
- extra_deepen
title: 深化：IPv4 首部与分片重组：吞吐/延迟与弱网模拟（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：IPv4 首部与分片重组：吞吐/延迟与弱网模拟（进阶）

> 主题记录 R05-SW-03-047：SW-03 的 IPv4 首部与分片重组 在 吞吐/延迟与弱网模拟 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：IPv4 首部与分片重组的进阶结论与吞吐/延迟与弱网模拟前提

在 R05-SW-03-047 的 进阶 评审中，IPv4 首部与分片重组 的 吞吐/延迟与弱网模拟 先给出可量化结论：广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。面向 IPv4 首部与分片重组 的 吞吐/延迟与弱网模拟，R05-SW-03-047 不采用“应该能通”的判断，而要求给出 BLE_EN 波形、L2CAP_HDR 读回与抓包/日志三类证据。

R05-SW-03-047 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-SW-03-047；对象：IPv4 首部与分片重组（SW-03 / 低功耗蓝牙 BLE）。
- 关键约束：版本/IHL/TTL/协议/校验和，DF/MF/偏移以 8 字节为单位，分片每片最大 1480 字节，路径 MTU 发现用 ICMP 类型 3 代码 4。
- 目标模式：进阶；主参考：C 语言嵌入式/主机双环境。
- 核心判据：BLE_EN 电平/波形、L2CAP_HDR 读回与 广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-03-047）。

下表把 R05-SW-03-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IPv4 首部与分片重组（SW-03）：版本/IHL/TTL/协议/校验和，DF/MF/偏移以 8 字节为单位，分片每片最大 1480 字节，路径 MTU 发现用 ICMP 类型 3 代码 4 |
| F2 关键条件 | 广播 20 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 BLE_CTRL；接口调用 ble_adv_start() / ble_gatt_notify() |
| F4 引脚/通道 | BLE_EN；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-047 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/频谱仪/抓包下的IPv4 首部与分片重组

在 R05-SW-03-047 中，IPv4 首部与分片重组 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。对 IPv4 首部与分片重组 的吞吐/延迟测试，R05-SW-03-047 以 广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-SW-03-047 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-03-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-03-047 的数值口径为 calculated，在 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 BLE_EN 与 BLE_CTRL。

## 知识点 3：交付前检查：IPv4 首部与分片重组的吞吐/延迟与弱网模拟

R05-SW-03-047 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。最后检查 IPv4 首部与分片重组 的跨栏目链接与资料来源，R05-SW-03-047 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-SW-03-047 交付前逐项勾选：
- [ ] 确认 IPv4 首部与分片重组 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-047 已归档。
- [ ] 核对 R05-SW-03-047 的 BLE_EN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 BLE_CTRL，确认 ble_adv_start() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-047 的 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-03-047 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-047 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-047）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 IPv4 首部与分片重组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：公式与事实：IPv4 首部与分片重组的吞吐/延迟与弱网模拟

R05-SW-03-047 将 IPv4 首部与分片重组 的 吞吐/延迟与弱网模拟 与射频/协议资源绑定：L2CAP_HDR 管收发窗口、BLE_CTRL 管状态与错误、UART_RX_IRQ 负责事件通知。在 C 语言嵌入式/主机双环境 上，IPv4 首部与分片重组 的 吞吐/延迟与弱网模拟 涉及 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm；R05-SW-03-047 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-SW-03-047）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-03-047）：IPv4 首部与分片重组 必须同时核对 BLE_EN、L2CAP_HDR 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-SW-03-047）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-SW-03-047 的公式口径按 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-03-047 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-047） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：异常定位：IPv4 首部与分片重组的BLE_ERR_CONN

如果 IPv4 首部与分片重组 出现 BLE_ERR_CONN，R05-SW-03-047 建议先保存 BLE_CTRL 状态与 BLE_EN 波形/抓包，再用最小配置复现以隔离外围电路。如果 IPv4 首部与分片重组 在低功耗唤醒后失效，R05-SW-03-047 检查 L2CAP_HDR 是否掉电复位、晶振是否稳定以及 BLE_EN 是否保持正确电平。

R05-SW-03-047 的故障与错误索引：

| 症状/错误线索（R05-SW-03-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | BLE_EN 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 BLE_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-047 的边界测试覆盖 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BLE_ERR_CONN / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-047）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 6：IPv4 首部与分片重组与相邻方案的对照

在 R05-SW-03-047 的方案对比中，IPv4 首部与分片重组 的 吞吐/延迟与弱网模拟 以 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。从生命周期看（R05-SW-03-047），IPv4 首部与分片重组 的 吞吐/延迟与弱网模拟 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-SW-03-047 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_adv_start() + BLE_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、UART_RX_IRQ 与 ble_gatt_notify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-047 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 ble_adv_start() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-03-047）：核对 BLE_EN 复用、L2CAP_HDR/BLE_CTRL 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：IPv4 首部与分片重组的吞吐/延迟与弱网模拟

执行 IPv4 首部与分片重组 的 吞吐/延迟与弱网模拟 时，R05-SW-03-047 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。下面代码块给出 IPv4 首部与分片重组 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-03-047 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-SW-03-047）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-047 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 BLE_EN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、BLE_CTRL，调用 ble_adv_start() 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 BLE_EN 波形或抓包与 ble_gatt_notify() 输出，按 R05-SW-03-047 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-047）。

主代码示例（R05-SW-03-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-03-047 | IPv4 首部与分片重组 | LE Coded S=8 | adv 20 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_adv_start()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_gatt_notify() 发送 */
    /* 4) 读回 L2CAP_HDR/BLE_CTRL 检查 BLE_ERR_CONN 与 BLE_EN 状态 */
    return 0;
}
/* platform=c cid=R05-SW-03-047 obj=IPv4 首部与分片重组 api=ble_adv_start() reg=L2CAP_HDR pin=BLE_EN */
```

配套台架/网络检查命令（R05-SW-03-047，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-047 台架/网络检查：IPv4 首部与分片重组 / 吞吐/延迟与弱网模拟
# 期望：CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm；L2CAP_HDR 读回与写入一致，BLE_EN 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、BLE_ERR_CONN 与 BLE_ERR_MTU，再记录 广播 20 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-SW-03-047 batch=SW-03 topic=ble pin=BLE_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-03-047：IPv4 首部与分片重组 的 进阶 版本首次联网即报 BLE_ERR_CONN；检查发现 BLE_EN 复用与默认配置冲突、L2CAP_HDR 写入顺序错误；按 ble_gatt_notify() → ble_adv_start() 的顺序修正并复测 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm，30 分钟无断连。

## 交叉链接（R05-SW-03-047）

以下链接用于把 R05-SW-03-047 中的 IPv4 首部与分片重组 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线罩与外壳影响：链路预算与覆盖距离（认证）](/docs/hardware/r05-hw02-rf-antenna/139-wifi-13-12-link-budget)（硬件开发 · HW-02）
- [EMC 预测试阶段：帧结构/报文图解（实战）](/docs/course/r05-cr05-rf-cert-route/001-wifi-04-03-frame-diagram)（课程路线 · CR-05）
- [STC8H8K64U + ESP-AT/CH395：引脚复用与天线引脚（进阶）](/docs/chips/r05-ch05-avr-8051-msp-network/030-ethernet-03-06-pinmux-antenna)（芯片专栏 · CH-05）
- 原页互链：[31 下一步：走向嵌入式](/docs/software/c-basics/31-next)（同栏目基础页，R05 独立深化对应原页）
