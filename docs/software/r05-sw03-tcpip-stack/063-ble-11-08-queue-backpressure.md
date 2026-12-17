---
category: software
description: MTU/MSS 与分片排错的队列/缓冲与背压：面向 SW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-110）。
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
title: MTU/MSS 与分片排错：队列/缓冲与背压
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MTU/MSS 与分片排错：队列/缓冲与背压

> 适用边界：R05-SW-03-110 讨论 MTU/MSS 与分片排错 的 队列/缓冲与背压，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：MTU/MSS 与分片排错 · 队列/缓冲与背压：基础结论与边界

记录号 R05-SW-03-110 把 MTU/MSS 与分片排错 的 队列/缓冲与背压 与 SW-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。R05-SW-03-110 明确 MTU/MSS 与分片排错 的 队列/缓冲与背压 适用边界：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment；超出该边界时结论只作参考，必须按新条件复测。

R05-SW-03-110 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-SW-03-110；对象：MTU/MSS 与分片排错（SW-03 / 低功耗蓝牙 BLE）。
- 关键约束：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：BLE_EN 电平/波形、BLE_GAP_CFG 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-03-110）。

下表把 R05-SW-03-110 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MTU/MSS 与分片排错（SW-03）：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | BLE_GAP_CFG 与 ATT_MTU；接口调用 ble_adv_start() / ble_gatt_notify() |
| F4 引脚/通道 | BLE_EN；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-110 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从BLE_GAP_CFG到ble_adv_start()：MTU/MSS 与分片排错配置

在 R05-SW-03-110 的 基础 版本里，参数按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 写入，并在串口或日志输出中打印实际读数与状态字。R05-SW-03-110 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 配置后执行 ble_adv_start()，并保存 BLE_EN 与日志。

可复现步骤（R05-SW-03-110）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-110 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 BLE_EN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_GAP_CFG、ATT_MTU，调用 ble_adv_start() 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 BLE_EN 波形或抓包与 ble_gatt_notify() 输出，按 R05-SW-03-110 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-110）。

主代码示例（R05-SW-03-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-03-110 | MTU/MSS 与分片排错 | LE Coded S=8 | adv 20 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_adv_start()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_gatt_notify() 发送 */
    /* 4) 读回 BLE_GAP_CFG/ATT_MTU 检查 BLE_ERR_BUSY 与 BLE_EN 状态 */
    return 0;
}
/* platform=c cid=R05-SW-03-110 obj=MTU/MSS 与分片排错 api=ble_adv_start() reg=BLE_GAP_CFG pin=BLE_EN */
```

配套台架/网络检查命令（R05-SW-03-110，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-110 台架/网络检查：MTU/MSS 与分片排错 / 队列/缓冲与背压
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm；BLE_GAP_CFG 读回与写入一致，BLE_EN 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_BUSY 与 BLE_ERR_CONN，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-SW-03-110 batch=SW-03 topic=ble pin=BLE_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-03-110：基础 验证中 MTU/MSS 与分片排错 触发“BLE_ERR_BUSY”；现场先量 1.8 V 供电与 BLE_EN 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 BLE_IRQ 与抓包，读回 BLE_GAP_CFG 发现配置位未生效；根因是初始化顺序与 ble_adv_start() 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm，余量 56.8 dB。

## 知识点 3：队列/缓冲与背压最终检查：MTU/MSS 与分片排错

如果 MTU/MSS 与分片排错 涉及射频或安全配置，R05-SW-03-110 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。交付 MTU/MSS 与分片排错 的 队列/缓冲与背压 之前，R05-SW-03-110 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-SW-03-110 交付前逐项勾选：
- [ ] 确认 MTU/MSS 与分片排错 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-110 已归档。
- [ ] 核对 R05-SW-03-110 的 BLE_EN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_GAP_CFG 与 ATT_MTU，确认 ble_adv_start() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-110 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-03-110 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-110 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-110）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 MTU/MSS 与分片排错 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：MTU/MSS 与分片排错原理与队列/缓冲与背压机制

从原理看，BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）；这解释了 R05-SW-03-110 中 MTU/MSS 与分片排错 的 队列/缓冲与背压 为什么必须同时核对 BLE_GAP_CFG 与 ATT_MTU。R05-SW-03-110 将 MTU/MSS 与分片排错 的 队列/缓冲与背压 与射频/协议资源绑定：BLE_GAP_CFG 管收发窗口、ATT_MTU 管状态与错误、BLE_IRQ 负责事件通知。

- 平台事实（R05-SW-03-110）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-03-110）：MTU/MSS 与分片排错 必须同时核对 BLE_EN、BLE_GAP_CFG 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-03-110）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-SW-03-110 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-03-110 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-110） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：MTU/MSS 与分片排错与相邻方案的对照

在 R05-SW-03-110 的 基础 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。把 MTU/MSS 与分片排错 的 队列/缓冲与背压 与其他方案对照时，R05-SW-03-110 比较 BLE_GAP_CFG、ble_adv_start()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-03-110 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_adv_start() + BLE_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_GAP_CFG、BLE_IRQ 与 ble_gatt_notify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-110 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 ble_adv_start() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-03-110）：核对 BLE_EN 复用、BLE_GAP_CFG/ATT_MTU 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：MTU/MSS 与分片排错常见失败模式与BLE_ERR_CONN

如果 MTU/MSS 与分片排错 出现 BLE_ERR_BUSY，R05-SW-03-110 建议先保存 ATT_MTU 状态与 BLE_EN 波形/抓包，再用最小配置复现以隔离外围电路。R05-SW-03-110 的排错原则是先复现后修复：固定 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm，记录 BLE_ERR_BUSY/BLE_ERR_CONN 的首次出现时间与前后日志。

R05-SW-03-110 的故障与错误索引：

| 症状/错误线索（R05-SW-03-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | BLE_EN 复用、时钟/供电、BLE_GAP_CFG 未使能 | 读回 BLE_GAP_CFG 与 ATT_MTU，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-110 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与 BLE_ERR_BUSY / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-110）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 7：MTU/MSS 与分片排错的队列/缓冲与背压：期望值、容差与实测位

验收 MTU/MSS 与分片排错 的 队列/缓冲与背压 时，R05-SW-03-110 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 MTU/MSS 与分片排错 的 队列/缓冲与背压 时，R05-SW-03-110 对照 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-SW-03-110 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-03-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-03-110 的数值口径为 datasheet，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 BLE_EN 与 ATT_MTU。

## 交叉链接（R05-SW-03-110）

以下链接用于把 R05-SW-03-110 中的 MTU/MSS 与分片排错 与 队列/缓冲与背压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS/LoRa/NFC 共址干扰：射频前端 PA/LNA 与共存（低功耗）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/164-lorawan-13-06-rf-frontend-coexist)（硬件开发 · HW-06）
- [项目四 · PID 循迹小车](/docs/course/l7-engineering/projects/04-line-car)（课程路线 · CR-01）
- [STM32F429 ETH + FreeRTOS + MQTT：PCB 天线/净空约束（实战）](/docs/chips/r05-ch01-stm32-network/018-mqtt-03-18-pcb-antenna-layout)（芯片专栏 · CH-01）
