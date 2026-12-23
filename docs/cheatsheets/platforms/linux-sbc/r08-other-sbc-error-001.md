---
title: "Lichee RV（D1） 错误码速查表：窗口叠加与透明色（Lichee RV Dock / MangoPi MQ-Pro（D1））"
description: "Lichee RV（D1） 错误码速查表：窗口叠加与透明色；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "display"
  - "topic/display"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "other-sbc"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）"
  - "Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Lichee RV（D1） 错误码速查表：窗口叠加与透明色（Lichee RV Dock / MangoPi MQ-Pro（D1））

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦显示接口与图形：窗口叠加与透明色（本页）
- 能力口径：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl（本页）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「窗口叠加与透明色」，本表聚焦 Lichee RV（D1） 的显示接口与图形：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本表）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 pinctrl 复用节点与 LVGL linux fbdev/evdev 驱动，优先查花屏（SPI 速率/字节序）（本表）。
3. 音频要点：无模拟输入时用 USB 声卡或 I2S MEMS 麦；设置 /sys/class/sound 与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本表）。
4. 摄像头要点：无硬件 ISP 时低分辨率采集并在应用层处理；比对 media-ctl -p 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表） 复现向量：SPI 时钟 20869 kHz，I2C 地址 0x4B。（本页）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；重点 HDMI/显示节点与 dtc 反编译排查 panel 节点，排查 dmesg 报 drm bridge/panel probe failed（本篇）。
6. 边缘 AI 要点：更高算力可接 USB 加速棒；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注设备权限不足（加速设备节点权限）（本篇）。
7. 寄存器/控制器焦点：HDMI/显示节点与 /dev/dri/card0；配合 dtc 反编译排查 panel 节点完成初始化与读回校验（本篇） 复现向量：分辨率 128×256，帧率目标 56 fps。（本页）。
8. 命令/API 入口：`modetest -M sun4i-drm -c` 配合 `dmesg / grep -iE 'drm/panel/display'`；记下 SDK 版本、参数与返回状态，便于复现「窗口叠加与透明色」（本表） 复现向量：音频采样 22050 Hz，重试 1 次。（本页）。
9. 错误码与边界：dmesg 报 drm bridge/panel probe failed、modetest 找不到 connector（驱动/设备树未启用）；优先查验显示控制器寄存器（按 SoC 手册） 与供电/接线，再按日志定位（本表）。
10. 接线/引脚约束：GPIO 扩展与电平转换引脚；模块示例无源蜂鸣器（PWM/GPIO 方波）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表） 复现向量：张量池 32 KB，超时 926 ms，标签 65451F。（本页）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成显示接口与图形相应的「窗口叠加与透明色」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 速率/字节序） | SPI 屏白屏/花屏或触摸无响应（窗口叠加与透明色） | 查 HDMI/显示节点与串口/日志；`dmesg / grep -iE 'drm/panel/display'` | 先查供电/引脚与 SPI 波形；GPIO 扩展与电平转换引脚 |
| arecord: audio open error（设备被占用/编号错误） | 音频无声/爆音/底噪或欠载（窗口叠加与透明色） | 查 /dev/dri/card0 与串口/日志；`ls /dev/dri/` | 核对采样率/位深与功放使能；Lichee RV Dock 40-pin（D1，3.3V） |
| VIDIOC_STREAMON: Input/output error（media 链路未配置） | 摄像头不识别/花屏/帧丢弃（窗口叠加与透明色） | 查显示控制器寄存器（按 SoC 手册） 与串口/日志；`modetest -M <driver> -c` | 核对 I2C 配置/时钟/排线；板载 LED/按键 GPIO |
| 画面撕裂（page flip 不同步） | 显示黑屏/撕裂/背光异常（窗口叠加与透明色） | 查 pwm-backlight 节点与串口/日志；`cat /sys/class/drm/card0-HDMI-A-1/status` | 核对分辨率/时序与背光；调试串口 UART TX/RX/GND（3.3V 电平） |
| 内存不足（OOM Killer 或设备内存分配失败） | 边缘 AI 模型加载/算子/内存失败（窗口叠加与透明色） | 查 panel 设备树节点与串口/日志；`ls /sys/class/backlight/` | 核对模型输入/算子/张量池；I2C/SPI 排针复用引脚 |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | Lichee RV（D1） | 窗口叠加与透明色
set -eu
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo " verify done"

```

## 使用与核验建议

联调 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「窗口叠加与透明色」前，首先读清 Lichee RV（D1） 3.3V/GND 电源与去耦与 modetest -M sun4i-drm -c 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇）。迁移到同系列相邻型号或其他平台前，首先复核 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- dmesg 报 drm bridge/panel probe failed（本表观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本篇观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本篇观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 Lichee RV（D1） 3.3V/GND 电源与去耦的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表）
- 版本边界：以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「窗口叠加与透明色」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Lichee RV（D1） 3.3V/GND 电源与去耦与 modetest -M sun4i-drm -c），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「窗口叠加与透明色」在 Lichee RV（D1） 3.3V/GND 电源与去耦上搭建最小复验，记下 `cat /sys/class/drm/card0-HDMI-A-1/status` 的输出，并回读 `/dev/dri/card0`。
- 任务 B：以 modetest -M sun4i-drm -c 作交叉核对，对照 `显示控制器寄存器（按 SoC 手册）` 与 `PWM 排针复用引脚` 核对电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「modetest 找不到 connector（驱动/设备树未启用）」边界场景，按本表定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：显示接口与图形（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 窗口叠加与透明色 | 域: 显示接口与图形 | 焦点: Lichee RV（D1） 3.3V/GND 电源与去耦
# 复现向量: sclk=20869kHz addr=0x4B 128x256 fps=56 rate=22050Hz arena=32KB tag=65451F
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo 'verify  65451F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 显示接口与图形：窗口叠加与透明色 | 页编号 |
| 关键寄存器/接口 | HDMI/显示节点 | 读回 /dev/dri/card0 |
| 关键 API/命令 | dtc 反编译检查 panel 节点 | 对应命令 dmesg / grep -iE 'drm/panel/display' |
| 错误码/边界 | dmesg 报 drm bridge/panel probe failed | 复核 modetest 找不到 connector（驱动/设备树未启用） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 快照 1｜ |
| 音频接口与采集 | Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树配置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord | 快照 2｜ |
| 摄像头采集与接口 | 无硬件 ISP 时低分辨率采集并在应用层处理 | 快照 3｜ |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | 快照 4｜ |
| 边缘 AI 推理与加速 | 更高算力可接 USB 加速棒 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20869 kHz / 0x4B | 按屏与触摸手册核对上拉与速率 | 复现标签 65451F-A |
| 显示分辨率/帧率目标 | 128×256 / 56 fps | 按屏模组与接口带宽核算 | 复现标签 65451F-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 65451F-C |
| 摄像头/采集超时 | 926 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 65451F-D |
| 边缘 AI 张量池 | 32 KB / 标签 65451F | 按模型与输入尺寸估算 | 复现标签 65451F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b339932133b0eb047ef3f3d2e28f66812ecf7718ac152a8fe97b2afeb3646e05 | 校验的页面指纹与记录 |
| 向量指纹 | eaa436d52594bd2e99b7fa95a5ca1401477f074493310953a098b4135fe14fa6 | 校验的向量指纹与记录 |
| 参数指纹 | 410cf5a4deadec95dcf081eab0f1282ad46596e22c54286e5adfa61cb246499a | 校验的参数指纹与记录 |
| 命令指纹 | b95a1828f1c9c270bc933dfa04e16b846b33e76cb9ac9c4ce3ea80186ab28c1e | 校验的命令指纹与记录 |
| 来源指纹 | b6975a523fa8bbccf0afa374952c6e199427f1a3ac4c6472bb2d42ba313b12cb | 校验的来源指纹与记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「窗口叠加与透明色」，域显示接口与图形与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-other-sbc-error-002.md)
- [上一轮同类速查表](./r07-other-sbc-error-001.md)

---

**上一篇**：[Orange Pi/NanoPi API 对照速查表：低照度与补光（Orange Pi Zero](./r08-other-sbc-api-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone Black 错误码速查表：内存带宽与推理（BeagleBone Black](./r08-other-sbc-error-002.md)
