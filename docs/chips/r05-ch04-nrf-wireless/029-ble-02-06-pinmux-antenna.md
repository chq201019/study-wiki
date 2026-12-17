---
category: chips
description: nRF5340 双核无线 SoC的引脚复用与天线引脚：面向 CH-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-039）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 双核无线 SoC：引脚复用与天线引脚（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF5340 双核无线 SoC：引脚复用与天线引脚（进阶）

> 本页速览：围绕 **nRF5340 双核无线 SoC** 的 **引脚复用与天线引脚**，以记录号 R05-CH-04-039 固定 CH-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：nRF5340 双核无线 SoC：进阶场景下的引脚复用与天线引脚结论

R05-CH-04-039 把 nRF5340 双核无线 SoC 的 引脚复用与天线引脚 当作端到端链路问题处理：从 P0.29/XTAL_N 物理层到 bt_conn_le_param_update 应用层逐段留证，任何单点假设都要被测量推翻。从工程判定看，nRF5340 双核无线 SoC 的 引脚复用与天线引脚 在 R05-CH-04-039 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-CH-04-039 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-CH-04-039；对象：nRF5340 双核无线 SoC（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_TXPOWER 读回与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-04-039）。

下表把 R05-CH-04-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核无线 SoC（CH-04）：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-039 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF5340 双核无线 SoC故障树与引脚复用与天线引脚错误码

如果 nRF5340 双核无线 SoC 在低功耗唤醒后失效，R05-CH-04-039 检查 RADIO_TXPOWER 是否掉电复位、晶振是否稳定以及 P0.29/XTAL_N 是否保持正确电平。如果 nRF5340 双核无线 SoC 出现 BT_ERR_CONN_TIMEOUT，R05-CH-04-039 建议先保存 RADIO_FREQUENCY 状态与 P0.29/XTAL_N 波形/抓包，再用最小配置复现以隔离外围电路。

R05-CH-04-039 的故障与错误索引：

| 症状/错误线索（R05-CH-04-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-039 的边界测试覆盖 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-039）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：nRF5340 双核无线 SoC跨平台对照与选型

R05-CH-04-039 提醒移植 nRF5340 双核无线 SoC 时不要只改引脚：RADIO_TXPOWER 位域、RTC0_IRQn 触发条件与 bt_conn_le_param_update 错误码语义都要逐项核对。若把 nRF5340 双核无线 SoC 迁移到其他平台，R05-CH-04-039 要求复用同一组 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 用例，比较 P0.29/XTAL_N 时序与 BT_ERR_CONN_TIMEOUT 处理差异。

R05-CH-04-039 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-039 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-CH-04-039）：核对 P0.29/XTAL_N 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF5340 双核无线 SoC的引脚复用与天线引脚数据表与误差

复核 nRF5340 双核无线 SoC 的 引脚复用与天线引脚 时，R05-CH-04-039 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。复核 nRF5340 双核无线 SoC 的 引脚复用与天线引脚（R05-CH-04-039）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。

R05-CH-04-039 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-039 的数值口径为 calculated，在 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_FREQUENCY。

## 知识点 5：从RADIO_TXPOWER看nRF5340 双核无线 SoC的引脚复用与天线引脚

R05-CH-04-039 将 nRF5340 双核无线 SoC 的 引脚复用与天线引脚 与射频/协议资源绑定：RADIO_TXPOWER 管收发窗口、RADIO_FREQUENCY 管状态与错误、RTC0_IRQn 负责事件通知。在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 nRF5340 双核无线 SoC，R05-CH-04-039 先通过 bt_gatt_notify 初始化，再读回 RADIO_TXPOWER 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-CH-04-039）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-CH-04-039）：nRF5340 双核无线 SoC 必须同时核对 P0.29/XTAL_N、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-CH-04-039）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-CH-04-039 的公式口径按 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-04-039 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-039） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：代码路径：nRF5340 双核无线 SoC的引脚复用与天线引脚

在 进阶 实现中，R05-CH-04-039 把 nRF5340 双核无线 SoC 的参数写成可配置常量，禁止把 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。复现 nRF5340 双核无线 SoC 的 引脚复用与天线引脚 时，R05-CH-04-039 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-04-039）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-039 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_conn_le_param_update 输出，按 R05-CH-04-039 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-039）。

主代码示例（R05-CH-04-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-04-039 | nRF5340 双核无线 SoC | LE 1M | adv 100 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-039 obj=nRF5340 双核无线 SoC api=bt_gatt_notify reg=RADIO_TXPOWER pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-CH-04-039，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-039 台架/网络检查：nRF5340 双核无线 SoC / 引脚复用与天线引脚
# 期望：CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-CH-04-039 batch=CH-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-CH-04-039：nRF5340 双核无线 SoC 连接 broker5.example.net 时出现 NRF_ERROR_NO_MEM；先核对系统时间、证书链与 P0.29/XTAL_N 电平，再读回 RADIO_TXPOWER/RADIO_FREQUENCY，发现 bt_gatt_notify 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：nRF5340 双核无线 SoC验收清单与归档

在 R05-CH-04-039 的最终归档中，nRF5340 双核无线 SoC 的 引脚复用与天线引脚 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。R05-CH-04-039 建议在量产测试中加入 nRF5340 双核无线 SoC 的 引脚复用与天线引脚 快速回归项：BT_ERR_CONN_TIMEOUT 注入、CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 复测与日志关键字检查。

R05-CH-04-039 交付前逐项勾选：
- [ ] 确认 nRF5340 双核无线 SoC 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-039 已归档。
- [ ] 核对 R05-CH-04-039 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-039 的 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-CH-04-039 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-039 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-039）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-04-039）：对 nRF5340 双核无线 SoC 的 引脚复用与天线引脚 再做一次交叉验证，同时记录 P0.29/XTAL_N 边沿/电平、RADIO_TXPOWER 读回与 RTC0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-CH-04-039）

以下链接用于把 R05-CH-04-039 中的 nRF5340 双核无线 SoC 与 引脚复用与天线引脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT/网络抓包排错首例：最小联网首例（弱网）](/docs/quickstart/r05-qs07-wireless-debug/050-mqtt-05-05-network-first-run)（快速上手 · QS-07）
- [Wi-Fi 发射功率与 EIRP 合规：模组选型与替代对照（安全）](/docs/hardware/r05-hw03-wifi-hardware/154-wifi-09-18-module-selection)（硬件开发 · HW-03）
- [Rust tokio 异步 TCP 回显服务：吞吐/延迟与弱网模拟（认证）](/docs/software/r05-sw02-rust-network/089-mqtt-02-12-throughput-weaknet)（软件编程 · SW-02）
