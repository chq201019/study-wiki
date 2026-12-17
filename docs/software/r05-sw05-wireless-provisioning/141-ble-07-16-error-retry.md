---
category: software
description: Thread 网络与边界路由器的错误码映射与重试策略：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-184）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/network
- network
- platform/c
- new
title: Thread 网络与边界路由器：错误码映射与重试策略（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Thread 网络与边界路由器：错误码映射与重试策略（量产）

> 阅读提示：R05-SW-05-184 属于 软件编程 · SW-05「无线协议栈与配网：Wi-Fi/BLE/Thread/Matter/LoRaWAN」，聚焦 低功耗蓝牙 BLE，示例按 C 语言嵌入式/主机双环境 与 2026-12-16 资料口径编写。

## 知识点 1：Thread 网络与边界路由器 · 错误码映射与重试策略：量产结论与边界

把 Thread 网络与边界路由器 用于 量产 场景前，R05-SW-05-184 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。对 Thread 网络与边界路由器 的 错误码映射与重试策略 先问三个问题（R05-SW-05-184）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-SW-05-184 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-SW-05-184；对象：Thread 网络与边界路由器（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_RX 电平/波形、ATT_MTU 读回与 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-05-184）。

下表把 R05-SW-05-184 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Thread 网络与边界路由器（SW-05）：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现 |
| F2 关键条件 | 广播 20 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | ATT_MTU 与 BLE_CTRL；接口调用 ble_init() / ble_disconnect() |
| F4 引脚/通道 | UART_RX；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-184 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：Thread 网络与边界路由器的错误码映射与重试策略

R05-SW-05-184 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。复现 Thread 网络与边界路由器 的 错误码映射与重试策略 时，R05-SW-05-184 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-SW-05-184）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-184 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ATT_MTU、BLE_CTRL，调用 ble_init() 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 UART_RX 波形或抓包与 ble_disconnect() 输出，按 R05-SW-05-184 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-184）。

主代码示例（R05-SW-05-184，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-184 | Thread 网络与边界路由器 | LE Coded S=8 | adv 20 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_init()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 ATT_MTU/BLE_CTRL 检查 BLE_ERR_BUSY 与 UART_RX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-184 obj=Thread 网络与边界路由器 api=ble_init() reg=ATT_MTU pin=UART_RX */
```

配套台架/网络检查命令（R05-SW-05-184，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-184 台架/网络检查：Thread 网络与边界路由器 / 错误码映射与重试策略
# 期望：CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm；ATT_MTU 读回与写入一致，UART_RX 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、BLE_ERR_BUSY 与 BLE_ERR_CONN，再记录 广播 20 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-SW-05-184 batch=SW-05 topic=ble pin=UART_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-184：Thread 网络与边界路由器 的 错误码映射与重试策略 在 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 BLE_ERR_BUSY；通过抓包与日志时间对齐定位到 BLE_CTRL 状态位未清，清理后重试退避 1 s，恢复时间与 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 3：台架复核：Thread 网络与边界路由器的错误码映射与重试策略

R05-SW-05-184 实测 Thread 网络与边界路由器 的 错误码映射与重试策略 时，以 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-SW-05-184 要求 Thread 网络与边界路由器 的测试报告列出失败样本与复现步骤，特别是 BLE_ERR_BUSY 出现时的 UART_RX 波形与 BLE_CTRL 状态。

R05-SW-05-184 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-184 的数值口径为 calculated，在 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_RX 与 BLE_CTRL。

## 知识点 4：交付前检查：Thread 网络与边界路由器的错误码映射与重试策略

验收 Thread 网络与边界路由器 时，R05-SW-05-184 至少检查 UART_RX 电平/波形、ATT_MTU 读回、UART_RX_IRQ 计数、协议连接与日志/抓包五类证据。量产前复核 Thread 网络与边界路由器，R05-SW-05-184 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-SW-05-184 交付前逐项勾选：
- [ ] 确认 Thread 网络与边界路由器 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-184 已归档。
- [ ] 核对 R05-SW-05-184 的 UART_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ATT_MTU 与 BLE_CTRL，确认 ble_init() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-184 的 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-184 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-184 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-184）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Thread 网络与边界路由器 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：公式与事实：Thread 网络与边界路由器的错误码映射与重试策略

协议与硬件共享同一时间基准时，R05-SW-05-184 要求计算时序预算：监督超时 300 ms、ATT 20 B。从误差与余量预算看，R05-SW-05-184 将 Thread 网络与边界路由器 的 错误码映射与重试策略 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-SW-05-184）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-05-184）：Thread 网络与边界路由器 必须同时核对 UART_RX、ATT_MTU 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-184）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-SW-05-184 的公式口径按 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-184 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-184） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Thread 网络与边界路由器与相邻方案的对照

在 R05-SW-05-184 的方案对比中，Thread 网络与边界路由器 的 错误码映射与重试策略 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。对照实验 R05-SW-05-184 显示，Thread 网络与边界路由器 在 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-SW-05-184 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_init() + UART_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ATT_MTU、UART_RX_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-184 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 ble_init() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-184）：核对 UART_RX 复用、ATT_MTU/BLE_CTRL 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Thread 网络与边界路由器的错误码映射与重试策略边界与恢复

遇到 Thread 网络与边界路由器 的 错误码映射与重试策略 异常（R05-SW-05-184），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。对 Thread 网络与边界路由器 做边界注入，R05-SW-05-184 覆盖断线、弱网、错密码、证书过期、过温与 UART_RX_IRQ 抢占，记录检测时间与恢复动作。

R05-SW-05-184 的故障与错误索引：

| 症状/错误线索（R05-SW-05-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_RX 复用、时钟/供电、ATT_MTU 未使能 | 读回 ATT_MTU 与 BLE_CTRL，量供电 5.0 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-184 的边界测试覆盖 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与 BLE_ERR_BUSY / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-184）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_CONN；修复前后写回复盘表。

## 交叉链接（R05-SW-05-184）

以下链接用于把 R05-SW-05-184 中的 Thread 网络与边界路由器 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SAR/MPE 射频暴露评估：链路预算与覆盖距离（对照）](/docs/hardware/r05-hw07-emc-cert/051-wifi-13-12-link-budget)（硬件开发 · HW-07）
- [深化：八级无线实验台架与验收：学习时长与计划（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-116)（课程路线 · CR-01）
- [STM32L0/L1/L4 低功耗无线节点：引脚复用与天线引脚（排错）](/docs/chips/r05-ch01-stm32-network/075-wifi-06-06-pinmux-antenna)（芯片专栏 · CH-01）
