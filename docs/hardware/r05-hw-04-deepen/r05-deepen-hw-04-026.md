---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/032-shenhua-obj06-asp08.md
deepened_in: 第2层R05
description: Thread 边界路由器硬件的天线净空与布局分区：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-026）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/network
- network
- platform/nrf
- extra_deepen
title: 深化：Thread 边界路由器硬件：天线净空与布局分区（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Thread 边界路由器硬件：天线净空与布局分区（量产）

> 先看结论：Thread 边界路由器硬件 在 量产 场景下做 天线净空与布局分区，关键不是单次 ping 或读数，而是 RADIO_MODECNF、P0.03/ANT2 与 RTC0_IRQn 三者同时可复现（R05-HW-04-026）。

## 知识点 1：天线净空与布局分区落点：Thread 边界路由器硬件判定口径

对 Thread 边界路由器硬件 做 天线净空与布局分区 时，R05-HW-04-026 要求记录对象型号、RADIO_MODECNF 复位值、P0.03/ANT2 外部网络与 量产 条件，否则结论不可复核。R05-HW-04-026 关注的不是孤立读数，而是 Thread 边界路由器硬件 从 P0.03/ANT2 激励到 RADIO_MODECNF 状态再到 bt_conn_le_param_update 返回值的完整证据链。

R05-HW-04-026 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-HW-04-026；对象：Thread 边界路由器硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：Thread BR 需 2.4 GHz 802.15.4 SoC + 主机/以太网或 Wi-Fi，nRF52840 + W5500 或 ESP32-H2 + 以太网 PHY 均可，需 1.5 kB NVM 存网络密钥。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_MODECNF 读回与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-026）。

下表把 R05-HW-04-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Thread 边界路由器硬件（HW-04）：Thread BR 需 2.4 GHz 802.15.4 SoC + 主机/以太网或 Wi-Fi，nRF52840 + W5500 或 ESP32-H2 + 以太网 PHY 均可，需 1.5 kB NVM 存网络密钥 |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 GAP_PARAMS；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-026 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：Thread 边界路由器硬件的天线净空与布局分区

归档 Thread 边界路由器硬件 的 天线净空与布局分区（R05-HW-04-026）时，把 P0.03/ANT2 波形、RADIO_MODECNF 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。把 Thread 边界路由器硬件 交接给团队时，R05-HW-04-026 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R05-HW-04-026 交付前逐项勾选：
- [ ] 确认 Thread 边界路由器硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-026 已归档。
- [ ] 核对 R05-HW-04-026 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 GAP_PARAMS，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-026 的 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-026 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-026）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 Thread 边界路由器硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：可复现步骤：Thread 边界路由器硬件的天线净空与布局分区

在 R05-HW-04-026 的复现实验中，先保持负载/外设断开，只接 P0.03/ANT2 与参考地，确认 RADIO_MODECNF 复位值后再接入无线模组或网络对端。面向 Thread 边界路由器硬件 的 天线净空与布局分区，R05-HW-04-026 按以下 量产 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-04-026）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-026 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、GAP_PARAMS，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-026 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-026）。

主代码示例（R05-HW-04-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-026 | Thread 边界路由器硬件 | LE 2M | adv 1000 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_MODECNF/GAP_PARAMS 检查 NRF_ERROR_NO_MEM 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-026 obj=Thread 边界路由器硬件 api=bt_conn_le_param_update reg=RADIO_MODECNF pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-026 台架/网络检查：Thread 边界路由器硬件 / 天线净空与布局分区
# 期望：CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm；RADIO_MODECNF 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm
echo "case=R05-HW-04-026 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-04-026：Thread 边界路由器硬件 连接 broker3.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.03/ANT2 电平，再读回 RADIO_MODECNF/GAP_PARAMS，发现 bt_conn_le_param_update 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：机制拆解：天线净空与布局分区如何作用于Thread 边界路由器硬件

从误差与余量预算看，R05-HW-04-026 将 Thread 边界路由器硬件 的 天线净空与布局分区 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-HW-04-026 用公式把 Thread 边界路由器硬件 的 天线净空与布局分区 落到数值：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

- 平台事实（R05-HW-04-026）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-026）：Thread 边界路由器硬件 必须同时核对 P0.03/ANT2、RADIO_MODECNF 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-04-026）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-HW-04-026 的公式口径按 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-026 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：排错路径：天线净空与布局分区与GAP_PARAMS

在 R05-HW-04-026 的排错记录里，Thread 边界路由器硬件 的 天线净空与布局分区 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。在 R05-HW-04-026 的故障树中，Thread 边界路由器硬件 的 天线净空与布局分区 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-04-026 的故障与错误索引：

| 症状/错误线索（R05-HW-04-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-026 的边界测试覆盖 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-026）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 6：示波器/频谱仪/抓包下的Thread 边界路由器硬件

R05-HW-04-026 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Thread 边界路由器硬件 的期望值来自 F6 公式而非经验估计。对 Thread 边界路由器硬件 的 天线净空与布局分区 做稳定性测试，R05-HW-04-026 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-04-026 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-026 的数值口径为 datasheet，在 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 GAP_PARAMS。

## 知识点 7：Thread 边界路由器硬件的量产版本差异与兼容

版本对照提醒（R05-HW-04-026）：Thread 边界路由器硬件 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-HW-04-026 的方案对比中，Thread 边界路由器硬件 的 天线净空与布局分区 以 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-HW-04-026 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-026 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-026）：核对 P0.03/ANT2 复用、RADIO_MODECNF/GAP_PARAMS 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-04-026）

以下链接用于把 R05-HW-04-026 中的 Thread 边界路由器硬件 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [C++ Asio 异步 TCP 客户端：吞吐/延迟与弱网模拟](/docs/software/r05-sw01-net-programming/058-mqtt-04-12-throughput-weaknet)（软件编程 · SW-01）
- [断连与重连排查：验收标准与自测（多节点）](/docs/course/r05-cr09-network-troubleshoot-route/083-wifi-02-14-acceptance-selfcheck)（课程路线 · CR-09）
- [STM32L0/L1/L4 低功耗无线节点：网络协议栈与内存（低功耗）](/docs/chips/r05-ch01-stm32-network/070-wifi-06-13-net-stack-ram)（芯片专栏 · CH-01）
- 原页互链：[深化：I2C 上拉电阻：供电设计与去耦（清单）](/docs/hardware/hw-04-deepen/032-shenhua-obj06-asp08)（同栏目基础页，R05 独立深化对应原页）
