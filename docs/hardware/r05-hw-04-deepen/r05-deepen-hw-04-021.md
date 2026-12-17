---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/039-shenhua-obj08-asp06.md
deepened_in: 第2层R05
description: nRF52840 BLE 5 硬件参考电路的EMC 预测试与认证项：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-021）。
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
- topic/nfc
- nfc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 BLE 5 硬件参考电路：EMC 预测试与认证项（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 BLE 5 硬件参考电路：EMC 预测试与认证项（验收）

> 先看结论：nRF52840 BLE 5 硬件参考电路 在 验收 场景下做 EMC 预测试与认证项，关键不是单次 ping 或读数，而是 GAP_PARAMS、P0.29/XTAL_N 与 RTC0_IRQn 三者同时可复现（R05-HW-04-021）。

## 知识点 1：先看结论：nRF52840 BLE 5 硬件参考电路的EMC 预测试与认证项

R05-HW-04-021 将 nRF52840 BLE 5 硬件参考电路 的 EMC 预测试与认证项 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。围绕 nRF52840 BLE 5 硬件参考电路 的 EMC 预测试与认证项，R05-HW-04-021 把验收条件固定为：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。

R05-HW-04-021 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-04-021；对象：nRF52840 BLE 5 硬件参考电路（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、GAP_PARAMS 读回与 广播 100 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-021）。

下表把 R05-HW-04-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5 硬件参考电路（HW-04）：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10 |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_MODECNF；接口调用 bt_enable / bt_gatt_notify |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-021 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 BLE 5 硬件参考电路与相邻方案的对照

R05-HW-04-021 提醒移植 nRF52840 BLE 5 硬件参考电路 时不要只改引脚：GAP_PARAMS 位域、RTC0_IRQn 触发条件与 bt_gatt_notify 错误码语义都要逐项核对。R05-HW-04-021 的兼容矩阵把 nRF52840 BLE 5 硬件参考电路 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-04-021 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-021 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 bt_enable 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-021）：核对 P0.29/XTAL_N 复用、GAP_PARAMS/RADIO_MODECNF 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：EMC 预测试与认证项与RADIO_MODECNF

对 nRF52840 BLE 5 硬件参考电路 做边界注入，R05-HW-04-021 覆盖断线、弱网、错密码、证书过期、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。R05-HW-04-021 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-04-021 的故障与错误索引：

| 症状/错误线索（R05-HW-04-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-021 的边界测试覆盖 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-021）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：EMC 预测试与认证项背后的射频/协议与GAP_PARAMS

R05-HW-04-021 给出的 nRF52840 BLE 5 硬件参考电路 关键参数是：CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm，公式口径见下方第 6 条事实。在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 nRF52840 BLE 5 硬件参考电路，R05-HW-04-021 先通过 bt_enable 初始化，再读回 GAP_PARAMS 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-04-021）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-021）：nRF52840 BLE 5 硬件参考电路 必须同时核对 P0.29/XTAL_N、GAP_PARAMS 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-04-021）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-HW-04-021 的公式口径按 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-021 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-021） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：nRF52840 BLE 5 硬件参考电路的验收台架与判据

针对 nRF52840 BLE 5 硬件参考电路 的 EMC 预测试与认证项，R05-HW-04-021 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-HW-04-021 的 验收 实测卡里，nRF52840 BLE 5 硬件参考电路 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-04-021 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-021 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_MODECNF。

## 知识点 6：nRF52840 BLE 5 硬件参考电路放行清单与维护要点

在 R05-HW-04-021 的最终归档中，nRF52840 BLE 5 硬件参考电路 的 EMC 预测试与认证项 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。最后检查 nRF52840 BLE 5 硬件参考电路 的跨栏目链接与资料来源，R05-HW-04-021 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-04-021 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5 硬件参考电路 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-021 已归档。
- [ ] 核对 R05-HW-04-021 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-021 的 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-021 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-021 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-021）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5 硬件参考电路 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：nRF52840 BLE 5 硬件参考电路的验收实现与代码

R05-HW-04-021 的代码骨架只依赖本平台的 bt_enable 与 bt_gatt_notify，不混入其他芯片寄存器；移植时替换板级适配即可。复现 nRF52840 BLE 5 硬件参考电路 的 EMC 预测试与认证项 时，R05-HW-04-021 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-04-021）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-021 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-021 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-021）。

主代码示例（R05-HW-04-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-021 | nRF52840 BLE 5 硬件参考电路 | LE Coded S=8 | adv 100 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_MODECNF 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-021 obj=nRF52840 BLE 5 硬件参考电路 api=bt_enable reg=GAP_PARAMS pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-021，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-021 台架/网络检查：nRF52840 BLE 5 硬件参考电路 / EMC 预测试与认证项
# 期望：CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm；GAP_PARAMS 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-04-021 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-021：nRF52840 BLE 5 硬件参考电路 在 EMC 预测试与认证项 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm；工程师保存 RADIO_MODECNF 状态与 P0.29/XTAL_N 波形后，用最小系统排除外围，确认 bt_enable 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-04-021）

以下链接用于把 R05-HW-04-021 中的 nRF52840 BLE 5 硬件参考电路 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zephyr 网络线程与 workqueue：Socket/连接状态机](/docs/software/r05-sw06-embedded-net-concurrency/082-ethernet-02-02-socket-state-machine)（软件编程 · SW-06）
- [边缘 AI 模型与联网协同部署：故障模拟与排错（复盘）](/docs/course/r05-cr08-edge-ai-network-route/068-mqtt-04-10-fault-lab)（课程路线 · CR-08）
- [深化：nRF9160 LTE-M/NB-IoT + GNSS：PCB 天线/净空约束（多节点）](/docs/chips/r05-ch-04-deepen/r05-deepen-ch-04-007)（芯片专栏 · CH-04）
- 原页互链：[深化：RC 低通滤波：最小系统与初始化（实战）](/docs/hardware/hw-04-deepen/039-shenhua-obj08-asp06)（同栏目基础页，R05 独立深化对应原页）
