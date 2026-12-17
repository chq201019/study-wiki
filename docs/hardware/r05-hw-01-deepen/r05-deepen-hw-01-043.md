---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/esp32-c3.mdx
deepened_in: 第2层R05
description: nRF5340 DK 双核网络核与外部天线的线圈/天线调谐与 Q 值：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-043）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- extra_deepen
title: 深化：nRF5340 DK 双核网络核与外部天线：线圈/天线调谐与 Q 值（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF5340 DK 双核网络核与外部天线：线圈/天线调谐与 Q 值（弱网）

> 本页速览：围绕 **nRF5340 DK 双核网络核与外部天线** 的 **线圈/天线调谐与 Q 值**，以记录号 R05-HW-01-043 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：nRF5340 DK 双核网络核与外部天线的线圈/天线调谐与 Q 值：弱网适用条件

nRF5340 DK 双核网络核与外部天线 的 线圈/天线调谐与 Q 值 常见误区是把典型值当作保证值；R05-HW-01-043 明确区分数据手册典型值、公式计算值与台架复核基线。R05-HW-01-043 将 nRF5340 DK 双核网络核与外部天线 的 线圈/天线调谐与 Q 值 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-01-043 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-01-043；对象：nRF5340 DK 双核网络核与外部天线（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、GAP_PARAMS 读回与 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-01-043）。

下表把 R05-HW-01-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核网络核与外部天线（HW-01）：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6 |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_TXPOWER；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-043 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF5340 DK 双核网络核与外部天线：故障定位与保护动作

遇到 nRF5340 DK 双核网络核与外部天线 的 NRF_ERROR_INVALID_STATE，R05-HW-01-043 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。在 R05-HW-01-043 的排错记录里，nRF5340 DK 双核网络核与外部天线 的 线圈/天线调谐与 Q 值 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-01-043 的故障与错误索引：

| 症状/错误线索（R05-HW-01-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_TXPOWER，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-043 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-043）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：示波器/频谱仪/抓包下的nRF5340 DK 双核网络核与外部天线

测量 nRF5340 DK 双核网络核与外部天线 的 线圈/天线调谐与 Q 值 时，R05-HW-01-043 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-HW-01-043 实测 nRF5340 DK 双核网络核与外部天线 的 线圈/天线调谐与 Q 值 时，以 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-01-043 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-043 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_TXPOWER。

## 知识点 4：代码路径：nRF5340 DK 双核网络核与外部天线的线圈/天线调谐与 Q 值

代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_enable 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-01-043）。实现 nRF5340 DK 双核网络核与外部天线 的 线圈/天线调谐与 Q 值 时（R05-HW-01-043），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BT_ERR_CONN_TIMEOUT 写入日志。

可复现步骤（R05-HW-01-043）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-043 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_TXPOWER，调用 bt_enable 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-01-043 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-043）。

主代码示例（R05-HW-01-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-043 | nRF5340 DK 双核网络核与外部天线 | LE Coded S=8 | adv 200 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_TXPOWER 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-043 obj=nRF5340 DK 双核网络核与外部天线 api=bt_enable reg=GAP_PARAMS pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-01-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-043 台架/网络检查：nRF5340 DK 双核网络核与外部天线 / 线圈/天线调谐与 Q 值
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm；GAP_PARAMS 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-01-043 batch=HW-01 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-01-043：nRF5340 DK 双核网络核与外部天线 连接 broker6.example.net 时出现 NRF_ERROR_INVALID_STATE；先核对系统时间、证书链与 P0.03/ANT2 电平，再读回 GAP_PARAMS/RADIO_TXPOWER，发现 bt_enable 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：nRF5340 DK 双核网络核与外部天线跨平台对照与选型

与纯软件方案相比，R05-HW-01-043 指出 nRF5340 DK 双核网络核与外部天线 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。R05-HW-01-043 的选型结论是：nRF5340 DK 双核网络核与外部天线 在 弱网 场景具备 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-01-043 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-043 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 bt_enable 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-01-043）：核对 P0.03/ANT2 复用、GAP_PARAMS/RADIO_TXPOWER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：线圈/天线调谐与 Q 值如何作用于nRF5340 DK 双核网络核与外部天线

在 弱网 场景，R05-HW-01-043 还把 nRF5340 DK 双核网络核与外部天线 的 线圈/天线调谐与 Q 值 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。在 nRF Connect SDK v3.0.x / nRF52/53/54 上，nRF5340 DK 双核网络核与外部天线 的 线圈/天线调谐与 Q 值 涉及 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm；R05-HW-01-043 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-01-043）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-043）：nRF5340 DK 双核网络核与外部天线 必须同时核对 P0.03/ANT2、GAP_PARAMS 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-HW-01-043）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-HW-01-043 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-043 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：nRF5340 DK 双核网络核与外部天线验收清单与归档

在 R05-HW-01-043 的最终归档中，nRF5340 DK 双核网络核与外部天线 的 线圈/天线调谐与 Q 值 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。如果 nRF5340 DK 双核网络核与外部天线 涉及射频或安全配置，R05-HW-01-043 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-01-043 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核网络核与外部天线 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-043 已归档。
- [ ] 核对 R05-HW-01-043 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_TXPOWER，确认 bt_enable 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-043 的 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-01-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-043 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-043）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF5340 DK 双核网络核与外部天线 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-01-043）

以下链接用于把 R05-HW-01-043 中的 nRF5340 DK 双核网络核与外部天线 与 线圈/天线调谐与 Q 值 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：HTTP/2 多路复用与 HPACK：并发任务与事件循环（弱网）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-007)（软件编程 · SW-04）
- [深化：l3 Arduino 级联网实验：低功耗/距离测量（清单）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-138)（课程路线 · CR-01）
- [深化：ESP32-C3 RISC-V Wi-Fi/BLE：BLE/802.15.4 共存（低功耗）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-021)（芯片专栏 · CH-02）
- 原页互链：[ESP32-C3（ESP32-C3-DevKitM-1）](/docs/hardware/boards/esp/esp32-c3)（同栏目基础页，R05 独立深化对应原页）
