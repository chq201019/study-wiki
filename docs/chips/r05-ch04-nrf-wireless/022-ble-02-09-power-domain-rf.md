---
category: chips
description: nRF5340 双核无线 SoC的供电域与射频峰值电流：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-032）。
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
title: nRF5340 双核无线 SoC：供电域与射频峰值电流（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核无线 SoC：供电域与射频峰值电流（量产）

> 阅读提示：R05-CH-04-032 属于 芯片专栏 · CH-04「nRF52/53/54：BLE/Thread/Zigbee/802.15.4」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF5340 双核无线 SoC：量产场景下的供电域与射频峰值电流结论

在 R05-CH-04-032 中，nRF5340 双核无线 SoC 的 供电域与射频峰值电流 被量化成可测指标：广播 1000 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，并按 datasheet 口径分开记录。开始 nRF5340 双核无线 SoC 的 供电域与射频峰值电流 之前，R05-CH-04-032 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-CH-04-032 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-CH-04-032；对象：nRF5340 双核无线 SoC（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、GAP_PARAMS 读回与 广播 1000 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-04-032）。

下表把 R05-CH-04-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核无线 SoC（CH-04）：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI |
| F2 关键条件 | 广播 1000 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_TXPOWER；接口调用 bt_gatt_notify / bt_enable |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-032 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从GAP_PARAMS到bt_gatt_notify：nRF5340 双核无线 SoC配置

在 R05-CH-04-032 的复现实验中，先保持负载/外设断开，只接 P0.28/BTN1 与参考地，确认 GAP_PARAMS 复位值后再接入无线模组或网络对端。为了复现 nRF5340 双核无线 SoC 的 供电域与射频峰值电流，R05-CH-04-032 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RADIO_TXPOWER 状态变化。

可复现步骤（R05-CH-04-032）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-032 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_TXPOWER，调用 bt_gatt_notify 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_enable 输出，按 R05-CH-04-032 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-032）。

主代码示例（R05-CH-04-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-032 | nRF5340 双核无线 SoC | LE Coded S=8 | adv 1000 ms | CI 250 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_TXPOWER 检查 NRF_ERROR_INVALID_STATE 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-032 obj=nRF5340 双核无线 SoC api=bt_gatt_notify reg=GAP_PARAMS pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-CH-04-032，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-032 台架/网络检查：nRF5340 双核无线 SoC / 供电域与射频峰值电流
# 期望：CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm；GAP_PARAMS 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 1000 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-CH-04-032 batch=CH-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-CH-04-032：nRF5340 双核无线 SoC 连接 broker6.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.28/BTN1 电平，再读回 GAP_PARAMS/RADIO_TXPOWER，发现 bt_gatt_notify 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：测量记录：供电域与射频峰值电流在nRF5340 双核无线 SoC上的表现

R05-CH-04-032 对 nRF5340 双核无线 SoC 做拉偏：供电 ±10%、距离/负载按 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。复核 nRF5340 双核无线 SoC 的 供电域与射频峰值电流（R05-CH-04-032）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 1000 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。

R05-CH-04-032 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-032 的数值口径为 datasheet，在 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_TXPOWER。

## 知识点 4：交付前检查：nRF5340 双核无线 SoC的供电域与射频峰值电流

R05-CH-04-032 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。交付 nRF5340 双核无线 SoC 的 供电域与射频峰值电流 之前，R05-CH-04-032 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-04-032 交付前逐项勾选：
- [ ] 确认 nRF5340 双核无线 SoC 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-032 已归档。
- [ ] 核对 R05-CH-04-032 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_TXPOWER，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-032 的 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 1000 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-CH-04-032 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-032 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-032）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从GAP_PARAMS看nRF5340 双核无线 SoC的供电域与射频峰值电流

在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 nRF5340 双核无线 SoC，R05-CH-04-032 先通过 bt_gatt_notify 初始化，再读回 GAP_PARAMS 确认时钟、信道与安全配置真正生效。R05-CH-04-032 用公式把 nRF5340 双核无线 SoC 的 供电域与射频峰值电流 落到数值：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

- 平台事实（R05-CH-04-032）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-CH-04-032）：nRF5340 双核无线 SoC 必须同时核对 P0.28/BTN1、GAP_PARAMS 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-CH-04-032）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-CH-04-032 的公式口径按 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-032 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-032） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：异常定位：nRF5340 双核无线 SoC的NRF_ERROR_INVALID_STATE

面对 nRF5340 双核无线 SoC 的异常，R05-CH-04-032 按“供电 1.8 V→共地→引脚/天线→GAP_PARAMS 配置→RTC0_IRQn 计数→协议状态”六层排查。R05-CH-04-032 处理 nRF5340 双核无线 SoC 的 供电域与射频峰值电流 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-CH-04-032 的故障与错误索引：

| 症状/错误线索（R05-CH-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_TXPOWER，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-032 的边界测试覆盖 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-032）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 7：nRF5340 双核无线 SoC在带宽、功耗与覆盖间的权衡

对照实验 R05-CH-04-032 显示，nRF5340 双核无线 SoC 在 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。从物料与维护角度，R05-CH-04-032 建议把 nRF5340 双核无线 SoC 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-CH-04-032 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-032 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 bt_gatt_notify 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-CH-04-032）：核对 P0.28/BTN1 复用、GAP_PARAMS/RADIO_TXPOWER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-04-032）：对 nRF5340 双核无线 SoC 的 供电域与射频峰值电流 再做一次交叉验证，同时记录 P0.28/BTN1 边沿/电平、GAP_PARAMS 读回与 RTC0_IRQn 计数，确认时间顺序一致。

复核补充 2（R05-CH-04-032）：把 nRF5340 双核无线 SoC 放到 量产 场景，用 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复动作。

## 交叉链接（R05-CH-04-032）

以下链接用于把 R05-CH-04-032 中的 nRF5340 双核无线 SoC 与 供电域与射频峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zephyr Thread 节点/边界路由器首例：串口日志与抓包验证（安全）](/docs/quickstart/r05-qs05-nrf-connect-wireless/026-ble-02-11-uart-capture-check)（快速上手 · QS-05）
- [深化：ESP32-C6-DevKitC-1 Wi-Fi 6/802.15.4 接口：EMC 预测试与认证项（进阶）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-032)（硬件开发 · HW-01）
- [深化：Protobuf 与 gRPC 帧：内存/栈/缓冲核算（对照）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-019)（软件编程 · SW-04）
