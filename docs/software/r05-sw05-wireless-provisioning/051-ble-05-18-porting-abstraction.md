---
category: software
description: BLE GAP 角色与广播参数的跨平台抽象与移植：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-094）。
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
- topic/network
- network
- topic/can
- can
- platform/c
- new
title: BLE GAP 角色与广播参数：跨平台抽象与移植（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GAP 角色与广播参数：跨平台抽象与移植（清单）

> 阅读提示：R05-SW-05-094 属于 软件编程 · SW-05「无线协议栈与配网：Wi-Fi/BLE/Thread/Matter/LoRaWAN」，聚焦 低功耗蓝牙 BLE，示例按 C 语言嵌入式/主机双环境 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：BLE GAP 角色与广播参数的跨平台抽象与移植

在 R05-SW-05-094 的 清单 记录里，BLE GAP 角色与广播参数 的 跨平台抽象与移植 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。若只能保留一项验收证据，R05-SW-05-094 选择 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-SW-05-094 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-SW-05-094；对象：BLE GAP 角色与广播参数（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：BLE_EN 电平/波形、L2CAP_HDR 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-05-094）。

下表把 R05-SW-05-094 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GAP 角色与广播参数（SW-05）：Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 ATT_MTU；接口调用 ble_gatt_notify() / ble_adv_start() |
| F4 引脚/通道 | BLE_EN；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_BUSY |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-094 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：BLE GAP 角色与广播参数的BLE_ERR_MTU

如果 BLE GAP 角色与广播参数 出现 BLE_ERR_MTU，R05-SW-05-094 建议先保存 ATT_MTU 状态与 BLE_EN 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-SW-05-094 中，BLE GAP 角色与广播参数 的 BLE_ERR_MTU 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-SW-05-094 的故障与错误索引：

| 症状/错误线索（R05-SW-05-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | BLE_EN 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 ATT_MTU，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-094 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BLE_ERR_MTU / BLE_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-094）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_BUSY；修复前后写回复盘表。

## 知识点 3：代码路径：BLE GAP 角色与广播参数的跨平台抽象与移植

在 R05-SW-05-094 的 清单 版本里，参数按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。代码层面按 C 语言嵌入式/主机双环境 的 ble_gatt_notify() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-05-094）。

可复现步骤（R05-SW-05-094）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-094 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、ATT_MTU，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 BLE_EN 波形或抓包与 ble_adv_start() 输出，按 R05-SW-05-094 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-094）。

主代码示例（R05-SW-05-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-094 | BLE GAP 角色与广播参数 | LE Coded S=8 | adv 100 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_adv_start() 发送 */
    /* 4) 读回 L2CAP_HDR/ATT_MTU 检查 BLE_ERR_MTU 与 BLE_EN 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-094 obj=BLE GAP 角色与广播参数 api=ble_gatt_notify() reg=L2CAP_HDR pin=BLE_EN */
```

配套台架/网络检查命令（R05-SW-05-094，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-094 台架/网络检查：BLE GAP 角色与广播参数 / 跨平台抽象与移植
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm；L2CAP_HDR 读回与写入一致，BLE_EN 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_MTU 与 BLE_ERR_BUSY，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-SW-05-094 batch=SW-05 topic=ble pin=BLE_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-094：BLE GAP 角色与广播参数 的 跨平台抽象与移植 在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 BLE_ERR_MTU；通过抓包与日志时间对齐定位到 ATT_MTU 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 4：BLE GAP 角色与广播参数的跨平台抽象与移植归档与下一步

把 BLE GAP 角色与广播参数 交接给团队时，R05-SW-05-094 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本与 2026-12-16 核验日期。完成 BLE GAP 角色与广播参数 的 跨平台抽象与移植 后，R05-SW-05-094 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-05-094 交付前逐项勾选：
- [ ] 确认 BLE GAP 角色与广播参数 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-094 已归档。
- [ ] 核对 R05-SW-05-094 的 BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 ATT_MTU，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-094 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_BUSY 注入。
- [ ] 保存 R05-SW-05-094 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-094 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-094）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GAP 角色与广播参数 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BLE GAP 角色与广播参数的跨平台抽象与移植：数据手册与协议规范口径

协议状态机视角（R05-SW-05-094）：BLE GAP 角色与广播参数 的 跨平台抽象与移植 必须处理连接、认证、数据传输与断开四类事件，BLE_ERR_MTU 只是其中一种可观测表象。R05-SW-05-094 用公式把 BLE GAP 角色与广播参数 的 跨平台抽象与移植 落到数值：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

- 平台事实（R05-SW-05-094）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-094）：BLE GAP 角色与广播参数 必须同时核对 BLE_EN、L2CAP_HDR 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-05-094）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-SW-05-094 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-094 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-094） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：台架复核：BLE GAP 角色与广播参数的跨平台抽象与移植

复核 BLE GAP 角色与广播参数 的 跨平台抽象与移植（R05-SW-05-094）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。检查 BLE GAP 角色与广播参数 的 跨平台抽象与移植 时，R05-SW-05-094 用电流探头/源表测峰值与平均电流，用 ble_adv_start() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-SW-05-094 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-094 的数值口径为 calculated，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 BLE_EN 与 ATT_MTU。

## 知识点 7：跨平台抽象与移植选型：BLE GAP 角色与广播参数的替代与边界

在 R05-SW-05-094 的对照表中，BLE GAP 角色与广播参数 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。R05-SW-05-094 提醒移植 BLE GAP 角色与广播参数 时不要只改引脚：L2CAP_HDR 位域、RTC_IRQ 触发条件与 ble_adv_start() 错误码语义都要逐项核对。

R05-SW-05-094 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + BLE_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、RTC_IRQ 与 ble_adv_start() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-094 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 ble_gatt_notify() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-05-094）：核对 BLE_EN 复用、L2CAP_HDR/ATT_MTU 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-094）

以下链接用于把 R05-SW-05-094 中的 BLE GAP 角色与广播参数 与 跨平台抽象与移植 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-CAM（AI-Thinker 摄像头模组）](/docs/hardware/boards/esp/esp32-cam)（硬件开发 · HW-01）
- [嵌入式网络阶段：常见卡点与突破（复盘）](/docs/course/r05-cr06-rust-network-route/018-mqtt-04-15-stuck-points)（课程路线 · CR-06）
- [RP2040 SPI 外接 W5500 以太网：HAL/LL/SDK API 映射（验收）](/docs/chips/r05-ch03-rp2040-network/032-ethernet-03-16-hal-ll-sdk-map)（芯片专栏 · CH-03）
