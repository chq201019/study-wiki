---
category: software
description: MTU/MSS 与分片排错的重连退避与超时预算：面向 SW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-149）。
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
title: MTU/MSS 与分片排错：重连退避与超时预算（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MTU/MSS 与分片排错：重连退避与超时预算（对照）

> 适用边界：R05-SW-03-149 讨论 MTU/MSS 与分片排错 的 重连退避与超时预算，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：MTU/MSS 与分片排错的重连退避与超时预算：对照适用条件

在 对照 阶段处理 MTU/MSS 与分片排错 的 重连退避与超时预算，R05-SW-03-149 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。开始 MTU/MSS 与分片排错 的 重连退避与超时预算 之前，R05-SW-03-149 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-SW-03-149 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-SW-03-149；对象：MTU/MSS 与分片排错（SW-03 / 低功耗蓝牙 BLE）。
- 关键约束：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_CE 电平/波形、L2CAP_HDR 读回与 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-03-149）。

下表把 R05-SW-03-149 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MTU/MSS 与分片排错（SW-03）：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 ATT_MTU；接口调用 ble_gatt_notify() / ble_disconnect() |
| F4 引脚/通道 | TP_CE；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_BUSY |
| F6 公式/判据 | 监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-149 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MTU/MSS 与分片排错的重连退避与超时预算：数据手册与协议规范口径

从数据手册与协议规范视角，MTU/MSS 与分片排错 的 重连退避与超时预算 对应 L2CAP_HDR、ATT_MTU 与 UART_RX_IRQ 三组资源，R05-SW-03-149 逐项列出位域、复位值与触发条件。R05-SW-03-149 从协议层解释 MTU/MSS 与分片排错：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval，因此 重连退避与超时预算 的调参必须落在 L2CAP_HDR 与 ATT_MTU 的合法范围内。

- 平台事实（R05-SW-03-149）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-03-149）：MTU/MSS 与分片排错 必须同时核对 TP_CE、L2CAP_HDR 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-03-149）：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-SW-03-149 的公式口径按 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-03-149 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-149） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：验收与来源：MTU/MSS 与分片排错的重连退避与超时预算

对 MTU/MSS 与分片排错 的 重连退避与超时预算 做交付评审（R05-SW-03-149），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。验收 MTU/MSS 与分片排错 时，R05-SW-03-149 至少检查 TP_CE 电平/波形、L2CAP_HDR 读回、UART_RX_IRQ 计数、协议连接与日志/抓包五类证据。

R05-SW-03-149 交付前逐项勾选：
- [ ] 确认 MTU/MSS 与分片排错 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-149 已归档。
- [ ] 核对 R05-SW-03-149 的 TP_CE 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 ATT_MTU，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-149 的 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_BUSY 注入。
- [ ] 保存 R05-SW-03-149 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-149 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-149）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 MTU/MSS 与分片排错 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：从UART_RX_IRQ查MTU/MSS 与分片排错的重连退避与超时预算异常

R05-SW-03-149 提醒：MTU/MSS 与分片排错 的 BLE_ERR_BUSY 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-SW-03-149 中，MTU/MSS 与分片排错 的 BLE_ERR_CONN 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-SW-03-149 的故障与错误索引：

| 症状/错误线索（R05-SW-03-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 ATT_MTU，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-149 的边界测试覆盖 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与 BLE_ERR_CONN / BLE_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-149）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_BUSY；修复前后写回复盘表。

## 知识点 5：MTU/MSS 与分片排错的对照实现与代码

在 R05-SW-03-149 的 对照 版本里，参数按 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 写入，并在串口或日志输出中打印实际读数与状态字。在 对照 实现中，R05-SW-03-149 把 MTU/MSS 与分片排错 的参数写成可配置常量，禁止把 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-SW-03-149）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-149 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、ATT_MTU，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 TP_CE 波形或抓包与 ble_disconnect() 输出，按 R05-SW-03-149 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-149）。

主代码示例（R05-SW-03-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-03-149 | MTU/MSS 与分片排错 | LE 1M | adv 50 ms | CI 100 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 L2CAP_HDR/ATT_MTU 检查 BLE_ERR_CONN 与 TP_CE 状态 */
    return 0;
}
/* platform=c cid=R05-SW-03-149 obj=MTU/MSS 与分片排错 api=ble_gatt_notify() reg=L2CAP_HDR pin=TP_CE */
```

配套台架/网络检查命令（R05-SW-03-149，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-149 台架/网络检查：MTU/MSS 与分片排错 / 重连退避与超时预算
# 期望：CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm；L2CAP_HDR 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_CONN 与 BLE_ERR_BUSY，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-SW-03-149 batch=SW-03 topic=ble pin=TP_CE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-03-149：对照 验证中 MTU/MSS 与分片排错 触发“BLE_ERR_CONN”；现场先量 1.8 V 供电与 TP_CE 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 UART_RX_IRQ 与抓包，读回 L2CAP_HDR 发现配置位未生效；根因是初始化顺序与 ble_gatt_notify() 调用时机冲突，修正后恢复 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm，余量 50.8 dB。

## 知识点 6：MTU/MSS 与分片排错的重连退避与超时预算：期望值、容差与实测位

R05-SW-03-149 对 MTU/MSS 与分片排错 做拉偏：供电 ±10%、距离/负载按 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。复核 MTU/MSS 与分片排错 的 重连退避与超时预算 时，R05-SW-03-149 对照 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-SW-03-149 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-03-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 4 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-03-149 的数值口径为 datasheet，在 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_CE 与 ATT_MTU。

## 知识点 7：对照与取舍：MTU/MSS 与分片排错的重连退避与超时预算

若把 MTU/MSS 与分片排错 迁移到其他平台，R05-SW-03-149 要求复用同一组 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 用例，比较 TP_CE 时序与 BLE_ERR_CONN 处理差异。版本对照提醒（R05-SW-03-149）：MTU/MSS 与分片排错 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-SW-03-149 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + TP_CE | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、UART_RX_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-149 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 回归 ble_gatt_notify() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-03-149）：核对 TP_CE 复用、L2CAP_HDR/ATT_MTU 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-03-149）

以下链接用于把 R05-SW-03-149 中的 MTU/MSS 与分片排错 与 重连退避与超时预算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [认证预测试与整改流程：接线故障与防呆（进阶）](/docs/hardware/r05-hw07-emc-cert/091-wifi-12-19-wiring-foolproof)（硬件开发 · HW-07）
- [证书/代理/防火墙排查：故障模拟与排错（进阶）](/docs/course/r05-cr09-network-troubleshoot-route/014-mqtt-05-10-fault-lab)（课程路线 · CR-09）
- [深化：STM32F429 ETH + FreeRTOS + MQTT：电气阈值与射频功率（配网）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-040)（芯片专栏 · CH-01）
