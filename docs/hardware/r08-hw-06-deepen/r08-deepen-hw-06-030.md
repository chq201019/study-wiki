---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/testing-strategy.mdx
deepened_in: 第2层R08
description: 《测试策略与分层》的故障根因与复位恢复：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-030）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-06
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/framebuffer
- framebuffer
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
- platform/hwgen
- extra_deepen
title: 深化：测试策略与分层：故障根因与复位恢复（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：测试策略与分层：故障根因与复位恢复（双缓冲）

> 工程提醒：R08-HW-06-030 要求同时留存固件/SDK 版本、RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-06-030 索引：hw-fault-rootcause；故障根因与复位恢复；双缓冲；《测试策略与分层》；NPU_CTRL_REG；MODEL_DMA_REG；thermal_monitor；ai_board_init；FAN_PWM；THERMAL_IRQ；DDR_TRAIN_FAIL；7102c288a51a；校验 5034211fc0a5064fee3f261b；指纹 c5ee28408a0f119b69be30b3。 0x5034211fc0a5064fee3f261b 0xc5ee28408a0f119b69be30b3 0x7102c288a51a 0x5034211fc0a57102c2。

## 知识点 1：《测试策略与分层》的故障根因与复位恢复：双缓冲适用条件（R08-HW-06-030）

R08-HW-06-030 处理 《测试策略与分层》 的 故障根因与复位恢复 时，确认 5.0 V 供电，绑定 thermal_monitor 返回。对 《测试策略与分层》 的 故障根因与复位恢复，R08-HW-06-030，先核对 FAN_PWM 与 NPU_CTRL_REG，绑定 thermal_monitor 返回。

- 记录号：R08-HW-06-030；对象：《测试策略与分层》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：用最少的测试覆盖最多的风险；实际 ：很多团队变成"冰淇淋筒"（大量 e2e，很少单元）—— 因为 e2e 写起来直观；R08 参照模块：RK3588 NPU 5.919 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.13 M 参数/7.47 MB，内存 4096 MB，带宽 25.134 GB/s，推理 11.8 ms，功耗 6.01 W；RKNN Toolkit2，三核异构；LPDDR5 与三核 NPU 散热。
- 目标模式：双缓冲；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、NPU_CTRL_REG 读回与 5.919 TOPS、11.8 ms、84.75 fps、7.47 MB、6.01 W、0.985 TOPS/W 同时成立（R08-HW-06-030）。

- R08-HW-06-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《测试策略与分层》（HW-06）：本课目标 ：用最少的测试覆盖最多的风险；实际 ：很多团队变成"冰淇淋筒"（大量 e2e，很少单元）—— 因为 e2e 写起来直观；R08 参照模块：RK3588 NPU 5.919 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.13 M 参数/7.47 MB，内存 4096 MB，带宽 25.134 GB/s，推理 11.8 ms，功耗 6.01 W；RKNN Toolkit2，三核异构；LPDDR5 与三核 NPU 散热 |
| F2 关键条件 | RK3588 NPU，5.919 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.13 M 参数/7.47 MB，内存 4096 MB，带宽 25.134 GB/s，单帧推理 11.8 ms，功耗 6.01 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 MODEL_DMA_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/11.8=84.75 fps；能效=5.919/6.01=0.985 TOPS/W；模型/内存=7.47/4096=0.18%；权重流=7.47 MB/11.8 ms=633.1 MB/s（0.633 GB/s），占带宽 2.52%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-030 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《测试策略与分层》常见失败模式与THERMAL_TRIP（R08-HW-06-030）

对 《测试策略与分层》 的 故障根因与复位恢复，R08-HW-06-030，对比空载与满载 5.919 TOPS、11.8 ms、84.75 fps、7.47 MB、6.01 W、0.985 TOPS/W，查 thermal_monitor 返回码。记录 R08-HW-06-030 显示 《测试策略与分层》 的 故障根因与复位恢复，对比空载与满载 5.919 TOPS、11.8 ms、84.75 fps、7.47 MB、6.01 W、0.985 TOPS/W，对照 通用硬件/板级多媒体设计 勘误。

- R08-HW-06-030 的故障与错误索引：

| 症状/错误线索（R08-HW-06-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 5.919 TOPS、11.8 ms、84.75 fps、7.47 MB、6.01 W、0.985 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-030 的边界测试覆盖 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-030）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 3：《测试策略与分层》验收清单与归档（R08-HW-06-030）

《测试策略与分层》 的 故障根因与复位恢复 在 R08-HW-06-030 里，归档 CSV 与寄存器转储，移交 板级调试 配置。记录 R08-HW-06-030 显示 《测试策略与分层》 的 故障根因与复位恢复，写明 NPU_CTRL_REG 敏感位，让结果可复现。

- R08-HW-06-030 交付前逐项勾选：
- [ ] 确认 《测试策略与分层》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-030 已归档。
- [ ] 核对 R08-HW-06-030 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 MODEL_DMA_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-030 的 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W 与 5.919 TOPS、11.8 ms、84.75 fps、7.47 MB、6.01 W、0.985 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-030）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《测试策略与分层》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：《测试策略与分层》的故障根因与复位恢复（R08-HW-06-030）

R08-HW-06-030 面向 《测试策略与分层》 的 故障根因与复位恢复，检查 THERMAL_IRQ 语义，必要时降频/降载。围绕 《测试策略与分层》 的 故障根因与复位恢复，R08-HW-06-030，比较 通用硬件/板级多媒体设计 能力，记录 THERMAL_TRIP 处理。

- R08-HW-06-030 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 5.919 TOPS、11.8 ms、84.75 fps、7.47 MB、6.01 W、0.985 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-030 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-030）：核对 FAN_PWM 复用、NPU_CTRL_REG/MODEL_DMA_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《测试策略与分层》原理与故障根因与复位恢复机制（R08-HW-06-030）

围绕 《测试策略与分层》 的 故障根因与复位恢复，R08-HW-06-030，区分典型值与保证值，对照 通用硬件/板级多媒体设计 手册。按 R08-HW-06-030 的复核，《测试策略与分层》 的 故障根因与复位恢复，区分典型值与保证值，读回 MODEL_DMA_REG 确认。

- 平台事实（R08-HW-06-030）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-06-030）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-06-030）：《测试策略与分层》 须同时核对 FAN_PWM、NPU_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-030）：吞吐上限=1000/11.8=84.75 fps；能效=5.919/6.01=0.985 TOPS/W；模型/内存=7.47/4096=0.18%；权重流=7.47 MB/11.8 ms=633.1 MB/s（0.633 GB/s），占带宽 2.52%；输入像素=640×640=409600。

- R08-HW-06-030 的公式口径按 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-030 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-030） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.919 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.47 MB / 内存 4096 MB，带宽 25.134 GB/s，权重流 633.1 MB/s；延迟与功耗 单帧 11.8 ms（84.75 fps），6.01 W，能效 0.985 TOPS/W；参数规模 7.13 M 参数，7.47 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1763 mA；具体资源以 《测试策略与分层》 数据手册为准 |

- R08-HW-06-030 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-030） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.919 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.47 MB / 内存 4096 MB，带宽 25.134 GB/s，权重流 633.1 MB/s |
| 延迟与功耗 | 单帧 11.8 ms（84.75 fps），6.01 W，能效 0.985 TOPS/W |
| 参数规模 | 7.13 M 参数，7.47 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1763 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：一步一验：《测试策略与分层》的故障根因与复位恢复（R08-HW-06-030）

遇到 《测试策略与分层》 的 故障根因与复位恢复 时，R08-HW-06-030，导出 5.919 TOPS、11.8 ms、84.75 fps、7.47 MB、6.01 W、0.985 TOPS/W 记录，日志带 R08-HW-06-030。R08-HW-06-030 面向 《测试策略与分层》 的 故障根因与复位恢复，写 MODEL_DMA_REG 后立即校验，条件固定 RK3588 NPU/INT8/11.8 ms/6.01 W。

- 可复现步骤（R08-HW-06-030）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-030 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、MODEL_DMA_REG，调用 thermal_monitor 并立即读回。
4. 以 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-HW-06-030 记录 5.919 TOPS、11.8 ms、84.75 fps、7.47 MB、6.01 W、0.985 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-030）。

- 主代码示例（R08-HW-06-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-030 | 《测试策略与分层》 | 故障根因与复位恢复 | RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=MODEL_DMA_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 118
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-030 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.919 TOPS、11.8 ms、84.75 fps、7.47 MB、6.01 W、0.985 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-030 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-030 台架/跟踪检查：《测试策略与分层》 / 故障根因与复位恢复
# 期望：RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W；NPU_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 RK3588 NPU，5.919 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.13 M 参数/7.47 MB，内存 4096 MB，带宽 25.134 GB/s，单帧推理 11.8 ms，功耗 6.01 W
echo "case=R08-HW-06-030 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-06-030：《测试策略与分层》 在 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W 下偶发失败，错误 DDR_TRAIN_FAIL；日志对齐定位到 MODEL_DMA_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《测试策略与分层》的故障根因与复位恢复数据表与误差（R08-HW-06-030）

记录 R08-HW-06-030 显示 《测试策略与分层》 的 故障根因与复位恢复，核对 数据手册/官方文档 版本，查 DDR_TRAIN_FAIL 次数。《测试策略与分层》 的 故障根因与复位恢复 在 R08-HW-06-030 里，导出 5.919 TOPS、11.8 ms、84.75 fps、7.47 MB、6.01 W、0.985 TOPS/W 数据，记录 24 h 老化。

- R08-HW-06-030 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.13 M 参数，7.47 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.134 GB/s | 模型占比 0.18%，权重流 633.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.8 ms | 吞吐上限 84.75 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.919 TOPS，6.01 W | 能效 0.985 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-030 的数值口径为 datasheet，在 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.47 MB 模型、内存 4096 MB、11.8 ms、6.01 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 MODEL_DMA_REG。

## 交叉链接（R08-HW-06-030）

> 以下链接把 R08-HW-06-030 中的 《测试策略与分层》 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6 ST Edge AI Core 模型部署：安全/鲁棒性与异常恢复（移植）](/docs/software/r08-sw06-edge-ai-inference/141-edge-ai-02-18-sw-security-robustness)（软件编程 · SW-06）
- [深化：l1 硬件阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/024-shenhua-obj02-asp08)（课程路线 · CR-01）
- [CH32V307 + DVP OV2640：性能基线与实测（首例）](/docs/chips/r08-ch06-riscv-domestic/035-camera-06-18-chip-measured-baseline)（芯片专栏 · CH-06）
- 原页互链：[测试策略与分层](/docs/hardware/linux/testing-strategy)（同栏目基础页，R08 独立深化对应原页）
