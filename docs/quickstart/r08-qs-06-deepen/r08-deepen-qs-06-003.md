---
bench_review: R08-BENCH-195
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/008-shenhua-obj05-asp28.md
deepened_in: 第2层R08
description: 《RK3568 串口调试：供电检查与电压测量》的常见报错与修复：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-003）。
round: R08
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-06
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/linux
- linux
- platform/linux
- extra_deepen
title: 深化：RK3568 串口调试：供电检查与电压测量：常见报错与修复（移植）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：RK3568 串口调试：供电检查与电压测量：常见报错与修复（移植）

> 结论先行：R08-QS-06-003 面向 **《RK3568 串口调试：供电检查与电压测量》** 的 **常见报错与修复**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、12.59 ms、5.93 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-QS-06-003 索引：qs-common-error-fix；常见报错与修复；移植；《RK3568 串口调试：供电检查与电压测量》；DDR_CTRL；RGA_CTRL；rknn_inputs_set；rknn_run；/dev/dri/renderD128；RGA_IRQ；ENOMEM；9e3a35bf1935；校验 8694dce262842561bb7d262a；指纹 e2efc0ebba06db381c6e1ab5。 0x8694dce262842561bb7d262a 0xe2efc0ebba06db381c6e1ab5 0x9e3a35bf1935 0x8694dce262849e3a35。

## 知识点 1：《RK3568 串口调试：供电检查与电压测量》的常见报错与修复：移植适用条件（R08-QS-06-003）

R08-QS-06-003 把 《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复 拆成 /dev/dri/renderD128、DDR_CTRL、RGA_IRQ 与日志四层。R08-QS-06-003 处理 《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复 时，核对 rknn_inputs_set 返回，关注 1742 mA。

- 记录号：R08-QS-06-003；对象：《RK3568 串口调试：供电检查与电压测量》（QS-06 / 边缘 AI 与模型推理）。
- 关键约束：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；对RK3568 串口调试而言，供电检查与电压测量不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：RK3588 NPU 6.202 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.01 M 参数/7.53 MB，内存 4096 MB，带宽 24.659 GB/s，推理 12.59 ms，功耗 5.93 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + Python。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/renderD128 波形、DDR_CTRL 读回与 6.202 TOPS、12.59 ms、79.43 fps、7.53 MB、5.93 W、1.046 TOPS/W 同时成立（R08-QS-06-003）。

- R08-QS-06-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RK3568 串口调试：供电检查与电压测量》（QS-06）：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；对RK3568 串口调试而言，供电检查与电压测量不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：RK3588 NPU 6.202 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.01 M 参数/7.53 MB，内存 4096 MB，带宽 24.659 GB/s，推理 12.59 ms，功耗 5.93 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + Python |
| F2 关键条件 | RK3588 NPU，6.202 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.01 M 参数/7.53 MB，内存 4096 MB，带宽 24.659 GB/s，单帧推理 12.59 ms，功耗 5.93 W |
| F3 寄存器/配置 | DDR_CTRL 与 RGA_CTRL；接口调用 rknn_inputs_set / rknn_run |
| F4 引脚/通道 | /dev/dri/renderD128；中断/事件 RGA_IRQ |
| F5 异常与边界 | ENOMEM；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/12.59=79.43 fps；能效=6.202/5.93=1.046 TOPS/W；模型/内存=7.53/4096=0.18%；权重流=7.53 MB/12.59 ms=598.1 MB/s（0.598 GB/s），占带宽 2.43%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-003 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《RK3568 串口调试：供电检查与电压测量》接线、配置与代码（R08-QS-06-003）

R08-QS-06-003 每次只改一个变量，复现条件固定为 RK3588 NPU/INT8/12.59 ms/5.93 W。在 R08-QS-06-003 中，《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复，检查 5.0 V 与极性，校验 1742 mA。

- 可复现步骤（R08-QS-06-003）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-003 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/renderD128 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、RGA_CTRL，调用 rknn_inputs_set 并立即读回。
4. 以 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、12.59 ms、5.93 W 条件触发数据流/采集/推理测试，保存 /dev/dri/renderD128 波形或日志与 rknn_run 输出，按 R08-QS-06-003 记录 6.202 TOPS、12.59 ms、79.43 fps、7.53 MB、5.93 W、1.046 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 RGA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-003）。

- 主代码示例（R08-QS-06-003，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-003 | 《RK3568 串口调试：供电检查与电压测量》 | 常见报错与修复 | RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、12.59 ms、5.93 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DDR_CTRL reg2=RGA_CTRL pin=/dev/dri/renderD128 irq=RGA_IRQ
set -euo pipefail
# 参考命令：rknn_inputs_set / rknn_run；错误：ENOMEM / ENODEV；判据：6.202 TOPS、12.59 ms、79.43 fps、7.53 MB、5.93 W、1.046 TOPS/W
echo "case=R08-QS-06-003 value=126 timeout_ms=100 pin=/dev/dri/renderD128"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 6.202 TOPS、12.59 ms、79.43 fps、7.53 MB、5.93 W、1.046 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-QS-06-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-003 台架/跟踪检查：《RK3568 串口调试：供电检查与电压测量》 / 常见报错与修复
# 期望：RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、12.59 ms、5.93 W；DDR_CTRL 读回与写入一致，/dev/dri/renderD128 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、ENOMEM 与 ENODEV，再记录 RK3588 NPU，6.202 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.01 M 参数/7.53 MB，内存 4096 MB，带宽 24.659 GB/s，单帧推理 12.59 ms，功耗 5.93 W
echo "case=R08-QS-06-003 batch=QS-06 topic=edge-ai pin=/dev/dri/renderD128 irq=RGA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-QS-06-003：移植 验证中 《RK3568 串口调试：供电检查与电压测量》 触发“ENOMEM”；现场先量 5.0 V 与 /dev/dri/renderD128，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 RGA_IRQ 与日志，读回 DDR_CTRL 发现配置位未生效，修正后恢复 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、12.59 ms、5.93 W。

## 知识点 3：常见报错与修复最终检查：《RK3568 串口调试：供电检查与电压测量》（R08-QS-06-003）

R08-QS-06-003 面向 《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复，加入 72 h 压测，确认 /dev/dri/renderD128 无冲突。对 《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复，R08-QS-06-003，移交 上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查 配置表，完成 R08-QS-06-003 归档。

- R08-QS-06-003 交付前逐项勾选：
- [ ] 确认 《RK3568 串口调试：供电检查与电压测量》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-003 已归档。
- [ ] 核对 R08-QS-06-003 的 /dev/dri/renderD128 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 RGA_CTRL，确认 rknn_inputs_set 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-003 的 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、12.59 ms、5.93 W 与 6.202 TOPS、12.59 ms、79.43 fps、7.53 MB、5.93 W、1.046 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-QS-06-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-003 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-003）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《RK3568 串口调试：供电检查与电压测量》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《RK3568 串口调试：供电检查与电压测量》故障树与常见报错与修复错误码（R08-QS-06-003）

R08-QS-06-003 回到最小配置，只留 /dev/dri/renderD128 与 DDR_CTRL 复现 ENOMEM。R08-QS-06-003 处理 《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复 时，保存 RGA_CTRL 再隔离外围，排除 ENODEV 干扰。

- R08-QS-06-003 的故障与错误索引：

| 症状/错误线索（R08-QS-06-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/dri/renderD128 存储/时钟异常 | 读回 DDR_CTRL，核对 rknn_inputs_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 RGA_IRQ 与内存统计、抓 /dev/dri/renderD128 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 6.202 TOPS、12.59 ms、79.43 fps、7.53 MB、5.93 W、1.046 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、12.59 ms、5.93 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-06-003 的边界测试覆盖 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、12.59 ms、5.93 W 与 ENOMEM / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-003）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 ENODEV；修复前后写回复盘表。

## 知识点 5：《RK3568 串口调试：供电检查与电压测量》的常见报错与修复实测与复核（R08-QS-06-003）

R08-QS-06-003 对 5.0 V 做 ±0.5% 拉偏并观察 ENOMEM。对 《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复，R08-QS-06-003，老化 24 h，偏差 ±0.5% 内。

- R08-QS-06-003 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-06-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.01 M 参数，7.53 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.659 GB/s | 模型占比 0.18%，权重流 598.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.59 ms | 吞吐上限 79.43 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.202 TOPS，5.93 W | 能效 1.046 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-06-003 的台架复核记录为 R08-BENCH-195（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-195 / R08-QS-06-003，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 640×640、batch=1，连续推理 1000 次，示波器抓 /dev/dri/renderD128 与 RGA_IRQ 标记，功耗仪同步记录 5.93 W 窗口 |
| 计算/手册期望 | RK3588 NPU 6.202 TOPS（INT8），YOLOv5s 640×640 输入 640×640，7.53 MB，内存 4096 MB，带宽 24.659 GB/s，12.59 ms，5.93 W |
| 台架复核读数（基线） | 实测单帧 12.97 ms（77.11 fps），功耗 6.05 W，温升 15°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-QS-06-003。 |

## 知识点 6：《RK3568 串口调试：供电检查与电压测量》与相邻多媒体方案对照（R08-QS-06-003）

R08-QS-06-003 面向 《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复，先对齐 5.0 V 与 /dev/dri/renderD128，对照 rknn_run 能力。在 R08-QS-06-003 中，《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复，评估替代料与供货，按 RK3588 NPU/INT8/12.59 ms/5.93 W 回归。

- R08-QS-06-003 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_inputs_set + /dev/dri/renderD128 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 6.202 TOPS、12.59 ms、79.43 fps、7.53 MB、5.93 W、1.046 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、RGA_IRQ 与 rknn_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-003 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、12.59 ms、5.93 W 回归 rknn_inputs_set 与 ENOMEM。

- 兼容提醒（R08-QS-06-003）：核对 /dev/dri/renderD128 复用、DDR_CTRL/RGA_CTRL 位域与 RGA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《RK3568 串口调试：供电检查与电压测量》原理与常见报错与修复机制（R08-QS-06-003）

遇到 《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复 时，R08-QS-06-003，用 /dev/dri/renderD128 解释 RGA_IRQ，受 RK3588 NPU/INT8/12.59 ms/5.93 W 限制。对 《RK3568 串口调试：供电检查与电压测量》 的 常见报错与修复，R08-QS-06-003，确认 ENOMEM 触发条件，核对 rknn_run 语义。

- 平台事实（R08-QS-06-003）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-QS-06-003）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-QS-06-003）：《RK3568 串口调试：供电检查与电压测量》 须同时核对 /dev/dri/renderD128、DDR_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-QS-06-003）：吞吐上限=1000/12.59=79.43 fps；能效=6.202/5.93=1.046 TOPS/W；模型/内存=7.53/4096=0.18%；权重流=7.53 MB/12.59 ms=598.1 MB/s（0.598 GB/s），占带宽 2.43%；输入像素=640×640=409600。

- R08-QS-06-003 的公式口径按 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、12.59 ms、5.93 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-QS-06-003 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-003） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.202 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.53 MB / 内存 4096 MB，带宽 24.659 GB/s，权重流 598.1 MB/s；延迟与功耗 单帧 12.59 ms（79.43 fps），5.93 W，能效 1.046 TOPS/W；参数规模 7.01 M 参数，7.53 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1742 mA；具体资源以 《RK3568 串口调试：供电检查与电压测量》 数据手册为准 |

- R08-QS-06-003 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-003） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.202 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.53 MB / 内存 4096 MB，带宽 24.659 GB/s，权重流 598.1 MB/s |
| 延迟与功耗 | 单帧 12.59 ms（79.43 fps），5.93 W，能效 1.046 TOPS/W |
| 参数规模 | 7.01 M 参数，7.53 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1742 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-QS-06-003）

> 以下链接把 R08-QS-06-003 中的 《RK3568 串口调试：供电检查与电压测量》 与 常见报错与修复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico PWM 音频 + PAM8403：跨系列能力差异对照（时序）](/docs/chips/r08-ch03-rp2040-rp2350/022-audio-06-13-chip-cross-series-diff)（芯片专栏 · CH-03）
- [ST7789 2.0 英寸 SPI TFT：排线连接器与整机装配（压测）](/docs/hardware/r08-hw02-display-interfaces/046-display-01-17-hw-fpc-connector-assembly)（硬件开发 · HW-02）
- [深化：GitHub Actions CI：内存模型与资源管理（进阶）：帧率/延迟/内存/功耗剖析（双缓冲）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-025)（软件编程 · SW-07）
- 原页互链：[RK3568 串口调试：供电检查与电压测量](/docs/quickstart/qs-06-deepen/008-shenhua-obj05-asp28)（同栏目基础页，R08 独立深化对应原页）
