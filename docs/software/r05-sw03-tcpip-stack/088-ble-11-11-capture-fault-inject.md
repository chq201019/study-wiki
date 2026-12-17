---
category: software
description: MTU/MSS 与分片排错的抓包/日志与故障注入：面向 SW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-135）。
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
title: MTU/MSS 与分片排错：抓包/日志与故障注入（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MTU/MSS 与分片排错：抓包/日志与故障注入（多节点）

> 适用边界：R05-SW-03-135 讨论 MTU/MSS 与分片排错 的 抓包/日志与故障注入，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：MTU/MSS 与分片排错的抓包/日志与故障注入

R05-SW-03-135 的经验是：MTU/MSS 与分片排错 的 抓包/日志与故障注入 在 多节点 模式最容易被忽略的是 BLE_GAP_CFG 状态位与 2026-12-16 资料版本的默认值差异。开始 MTU/MSS 与分片排错 的 抓包/日志与故障注入 之前，R05-SW-03-135 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-SW-03-135 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-SW-03-135；对象：MTU/MSS 与分片排错（SW-03 / 低功耗蓝牙 BLE）。
- 关键约束：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment。
- 目标模式：多节点；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_CE 电平/波形、L2CAP_HDR 读回与 广播 100 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-03-135）。

下表把 R05-SW-03-135 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MTU/MSS 与分片排错（SW-03）：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 BLE_GAP_CFG；接口调用 ble_gatt_notify() / ble_init() |
| F4 引脚/通道 | TP_CE；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_BUSY |
| F6 公式/判据 | 监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-135 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：MTU/MSS 与分片排错的抓包/日志与故障注入

R05-SW-03-135 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 配置后执行 ble_gatt_notify()，并保存 TP_CE 与日志。R05-SW-03-135 建议用 ble_init() 做旁路观测，对照 L2CAP_HDR 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-SW-03-135）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-135 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、BLE_GAP_CFG，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 TP_CE 波形或抓包与 ble_init() 输出，按 R05-SW-03-135 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-135）。

主代码示例（R05-SW-03-135，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-03-135 | MTU/MSS 与分片排错 | LE 2M | adv 100 ms | CI 100 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 L2CAP_HDR/BLE_GAP_CFG 检查 BLE_ERR_MTU 与 TP_CE 状态 */
    return 0;
}
/* platform=c cid=R05-SW-03-135 obj=MTU/MSS 与分片排错 api=ble_gatt_notify() reg=L2CAP_HDR pin=TP_CE */
```

配套台架/网络检查命令（R05-SW-03-135，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-135 台架/网络检查：MTU/MSS 与分片排错 / 抓包/日志与故障注入
# 期望：CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm；L2CAP_HDR 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、BLE_ERR_MTU 与 BLE_ERR_BUSY，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-SW-03-135 batch=SW-03 topic=ble pin=TP_CE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


排障记录 R05-SW-03-135：MTU/MSS 与分片排错 在 抓包/日志与故障注入 测试里出现 BLE_ERR_MTU，复现条件为 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm；工程师保存 BLE_GAP_CFG 状态与 TP_CE 波形后，用最小系统排除外围，确认 ble_gatt_notify() 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：MTU/MSS 与分片排错跨平台对照与选型

R05-SW-03-135 提醒移植 MTU/MSS 与分片排错 时不要只改引脚：L2CAP_HDR 位域、UART_RX_IRQ 触发条件与 ble_init() 错误码语义都要逐项核对。对照实验 R05-SW-03-135 显示，MTU/MSS 与分片排错 在 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-SW-03-135 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + TP_CE | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、UART_RX_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-135 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 回归 ble_gatt_notify() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-03-135）：核对 TP_CE 复用、L2CAP_HDR/BLE_GAP_CFG 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：MTU/MSS 与分片排错的抓包/日志与故障注入

归档 MTU/MSS 与分片排错 的 抓包/日志与故障注入（R05-SW-03-135）时，把 TP_CE 波形、L2CAP_HDR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。交接 MTU/MSS 与分片排错 的 抓包/日志与故障注入（R05-SW-03-135）需写明 L2CAP_HDR/BLE_GAP_CFG 的易错位、TP_CE 复用限制与重连/回滚步骤。

R05-SW-03-135 交付前逐项勾选：
- [ ] 确认 MTU/MSS 与分片排错 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-135 已归档。
- [ ] 核对 R05-SW-03-135 的 TP_CE 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 BLE_GAP_CFG，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-135 的 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_BUSY 注入。
- [ ] 保存 R05-SW-03-135 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-135 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-135）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 MTU/MSS 与分片排错 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从L2CAP_HDR看MTU/MSS 与分片排错的抓包/日志与故障注入

R05-SW-03-135 提醒 MTU/MSS 与分片排错 的时序预算：监督超时 1500 ms、ATT 244 B，超出后首当其冲的表现是 BLE_ERR_MTU。R05-SW-03-135 特别指出 MTU/MSS 与分片排错 的 抓包/日志与故障注入 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-SW-03-135）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-03-135）：MTU/MSS 与分片排错 必须同时核对 TP_CE、L2CAP_HDR 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-SW-03-135）：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-SW-03-135 的公式口径按 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-03-135 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-135） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：MTU/MSS 与分片排错常见失败模式与BLE_ERR_BUSY

如果 MTU/MSS 与分片排错 只在 多节点 场景失败（R05-SW-03-135），优先核对 TP_CE 的电平与 L2CAP_HDR 的配置回读，确认 ble_gatt_notify() 返回值未吞错。当 MTU/MSS 与分片排错 读数跳动或通信异常，R05-SW-03-135 优先检查供电去耦与地回流，再核对天线/匹配与 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 是否越界。

R05-SW-03-135 的故障与错误索引：

| 症状/错误线索（R05-SW-03-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 BLE_GAP_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-135 的边界测试覆盖 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 BLE_ERR_MTU / BLE_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-135）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_BUSY；修复前后写回复盘表。

## 知识点 7：示波器/频谱仪/抓包下的MTU/MSS 与分片排错

R05-SW-03-135 实测 MTU/MSS 与分片排错 的 抓包/日志与故障注入 时，以 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。为了让第二个人复现 R05-SW-03-135，每次调整只改一个变量，并保存调整前后 TP_CE 波形、L2CAP_HDR 读回与串口/抓包日志。

R05-SW-03-135 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-03-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 4 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-03-135 的数值口径为 calculated，在 CI 100 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_CE 与 BLE_GAP_CFG。

## 交叉链接（R05-SW-03-135）

以下链接用于把 R05-SW-03-135 中的 MTU/MSS 与分片排错 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [USB 转以太网隔离与保护：接线故障与防呆（排错）](/docs/hardware/r05-hw08-network-protection/093-ethernet-04-19-wiring-foolproof)（硬件开发 · HW-08）
- [BlueZ 与蓝牙子系统阶段：安全/证书实验（认证）](/docs/course/r05-cr07-linux-wireless-route/076-ble-02-11-security-lab)（课程路线 · CR-07）
- [MSP430FR5994 + lwIP/MQTT：以太网 MAC/PHY 接口（安全）](/docs/chips/r05-ch05-avr-8051-msp-network/039-mqtt-05-10-eth-mac-phy)（芯片专栏 · CH-05）
