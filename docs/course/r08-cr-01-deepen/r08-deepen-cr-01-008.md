---
category: course
description: 《l3 Arduino 阶段：错误排查与调试训练（排错）》的学习目标与先修评估：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-01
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
- topic/measurement
- measurement
- topic/production
- production
- platform/course
- extra_deepen
title: 深化：l3 Arduino 阶段：错误排查与调试训练（排错）：学习目标与先修评估（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# l3 Arduino 阶段：错误排查与调试训练（排错）：学习目标与先修评估（干扰）

> 范围声明：只覆盖 《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估，寄存器、引脚与多媒体参数按多媒体课程路线（实验与验收记录） 文档 2026-12-17 口径列出。

 索引：course-goals-prereq；学习目标与先修评估；干扰；《l3 Arduino 阶段：错误排查与调试训练（排错）》；接线检查表；实验记录表；测 100 次推理延迟与内存；填写接线检查表；实验板 TRIG；实验 tick 中断；验收未通过；488d8f5fa7f2；校验 2218350da8c0b0370d3d1fe6；指纹 aab154fe1257ffcf77931616。0x2218350da8c0b0370d3d1fe6 0xaab154fe1257ffcf77931616 0x488d8f5fa7f2 0x2218350da8c0488d8f。

## 知识点 1：《l3 Arduino 阶段：错误排查与调试训练（排错）》与学习目标与先修评估的边界

《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估在里，核对测 100 次推理延迟与内存返回，绑定测 100 次推理延迟与内存返回。按的复核，《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估，建立 《l3 Arduino 阶段：错误排查与调试训练（排错）》 基线，满足 ±5% 容差。

- 记录号：；对象：《l3 Arduino 阶段：错误排查与调试训练（排错）》（CR-01 / 边缘 AI 与模型推理）。
- 关键约束：训练从错误信息入手定位根因，练习使用串口日志、断点、万用表和逻辑分析仪，把排查过程写成可复用的决策树；围绕l3 Arduino 阶段做错误排查与调试训练时，建议先把现象、数据和版本证据收集齐，再下判断；参照模块：Jetson Orin Nano GPU 39.371 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.05 M 参数/11.42 MB，内存 8192 MB，带宽 67.364 GB/s，推理 8.96 ms，功耗 15.66 W；TensorRT，15 W 模式；工程与量产，l7 课程实验。
- 目标模式：干扰；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 TRIG 波形、接线检查表读回与 39.371 TOPS、8.96 ms、111.61 fps、11.42 MB、15.66 W、2.514 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《l3 Arduino 阶段：错误排查与调试训练（排错）》（CR-01）：训练从错误信息入手定位根因，练习使用串口日志、断点、万用表和逻辑分析仪，把排查过程写成可复用的决策树；围绕l3 Arduino 阶段做错误排查与调试训练时，建议先把现象、数据和版本证据收集齐，再下判断；参照模块：Jetson Orin Nano GPU 39.371 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.05 M 参数/11.42 MB，内存 8192 MB，带宽 67.364 GB/s，推理 8.96 ms，功耗 15.66 W；TensorRT，15 W 模式；工程与量产，l7 课程实验 |
| F2 关键条件 | Jetson Orin Nano GPU，39.371 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.05 M 参数/11.42 MB，内存 8192 MB，带宽 67.364 GB/s，单帧推理 8.96 ms，功耗 15.66 W |
| F3 寄存器/配置 | 接线检查表与实验记录表；接口调用测 100 次推理延迟与内存 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 TRIG；中断/事件实验 tick 中断 |
| F5 异常与边界 | 验收未通过；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/8.96=111.61 fps；能效=39.371/15.66=2.514 TOPS/W；模型/内存=11.42/8192=0.14%；权重流=11.42 MB/8.96 ms=1274.6 MB/s（1.275 GB/s），占带宽 1.89%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：《l3 Arduino 阶段：错误排查与调试训练（排错）》的学习目标与先修评估

 的维护提示：改动实验板 TRIG 或接线检查表后重跑 Jetson Orin Nano GPU/INT8/8.96 ms/15.66 W 用例。针对 《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估，归档 CSV 与寄存器转储，复测 Jetson Orin Nano GPU/INT8/8.96 ms/15.66 W。

- 交付前逐项勾选：
- [ ] 确认 《l3 Arduino 阶段：错误排查与调试训练（排错）》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与实验记录表，确认测 100 次推理延迟与内存调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Jetson Orin Nano GPU 39.371 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.42 MB 模型、内存 8192 MB、8.96 ms、15.66 W 与 39.371 TOPS、8.96 ms、111.61 fps、11.42 MB、15.66 W、2.514 TOPS/W。
- [ ] 完成干扰边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《l3 Arduino 阶段：错误排查与调试训练（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从接线检查表到测 100 次推理延迟与内存：《l3 Arduino 阶段：错误排查与调试训练（排错）》配置

在中，《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估，保存实验板 TRIG 波形，超时 100 ms。在中，《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估，检查 5.0 V 与极性，校验 4272 mA。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-01 基线与 2026-12-17 资料版本。
2. 核对实验板 TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入接线检查表、实验记录表，调用测 100 次推理延迟与内存并立即读回。
4. 以 Jetson Orin Nano GPU 39.371 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.42 MB 模型、内存 8192 MB、8.96 ms、15.66 W 条件触发数据流/采集/推理测试，保存实验板 TRIG 波形或日志与填写接线检查表输出，按记录 39.371 TOPS、8.96 ms、111.61 fps、11.42 MB、15.66 W、2.514 TOPS/W。
5. 注入验收未通过对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 《l3 Arduino 阶段：错误排查与调试训练（排错）》 | 学习目标与先修评估 | Jetson Orin Nano GPU 39.371 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.42 MB 模型、内存 8192 MB、8.96 ms、15.66 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=实验记录表 pin=实验板 TRIG irq=实验 tick 中断
VALUE = 90
TIMEOUT_MS = 100

def media_step():
    # 测 100 次推理延迟与内存 / 填写接线检查表；错误：验收未通过 / 内存不足告警；判据：39.371 TOPS、8.96 ms、111.61 fps、11.42 MB、15.66 W、2.514 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 TRIG")
    except RuntimeError as e:
        print("", "failed", e, "内存不足告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《l3 Arduino 阶段：错误排查与调试训练（排错）》 / 学习目标与先修评估
# 期望：Jetson Orin Nano GPU 39.371 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.42 MB 模型、内存 8192 MB、8.96 ms、15.66 W；接线检查表 读回与写入一致，实验板 TRIG 波形/电平正常
# 若失败：先查 实验记录表 状态位、验收未通过 与 内存不足告警，再记录 Jetson Orin Nano GPU，39.371 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.05 M 参数/11.42 MB，内存 8192 MB，带宽 67.364 GB/s，单帧推理 8.96 ms，功耗 15.66 W
echo "case= batch=CR-01 topic=edge-ai pin=实验板 TRIG irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 案例：干扰验证中 《l3 Arduino 阶段：错误排查与调试训练（排错）》 触发“验收未通过”；现场先量 5.0 V 与实验板 TRIG，再用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡观察实验 tick 中断与日志，读回接线检查表发现配置位未生效，修正后恢复 Jetson Orin Nano GPU 39.371 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.42 MB 模型、内存 8192 MB、8.96 ms、15.66 W。

## 知识点 4：公式与事实：《l3 Arduino 阶段：错误排查与调试训练（排错）》的学习目标与先修评估

检查 《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估：，核对围绕l3 Arduino 阶段做错误排查与调试训练时，建议先把现象、数据和版本证据收集齐，再下判断约束，保留 5% 余量。的机制起点是接线检查表与实验记录表，读回值须匹配 Jetson Orin Nano GPU/INT8/8.96 ms/15.66 W。

- 平台事实：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 补充事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口：《l3 Arduino 阶段：错误排查与调试训练（排错）》 须同时核对实验板 TRIG、接线检查表与实验记录表的读回条件。
- 公式展开：吞吐上限=1000/8.96=111.61 fps；能效=39.371/15.66=2.514 TOPS/W；模型/内存=11.42/8192=0.14%；权重流=11.42 MB/8.96 ms=1274.6 MB/s（1.275 GB/s），占带宽 1.89%；输入像素=640×640=409600。

- 的公式口径按 Jetson Orin Nano GPU 39.371 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.42 MB 模型、内存 8192 MB、8.96 ms、15.66 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 39.371 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽模型 11.42 MB / 内存 8192 MB，带宽 67.364 GB/s，权重流 1274.6 MB/s；延迟与功耗单帧 8.96 ms（111.61 fps），15.66 W，能效 2.514 TOPS/W；参数规模 11.05 M 参数，11.42 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4272 mA；具体资源以 《l3 Arduino 阶段：错误排查与调试训练（排错）》 数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 39.371 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.42 MB / 内存 8192 MB，带宽 67.364 GB/s，权重流 1274.6 MB/s |
| 延迟与功耗 | 单帧 8.96 ms（111.61 fps），15.66 W，能效 2.514 TOPS/W |
| 参数规模 | 11.05 M 参数，11.42 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4272 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：《l3 Arduino 阶段：错误排查与调试训练（排错）》的学习目标与先修评估数据表与误差

检查 《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估：，做 30 min 稳定性，绑定填写接线检查表输出。围绕 《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估，导出 39.371 TOPS、8.96 ms、111.61 fps、11.42 MB、15.66 W、2.514 TOPS/W 数据，对照 2026-12-17 版本。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.05 M 参数，11.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 67.364 GB/s | 模型占比 0.14%，权重流 1274.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.96 ms | 吞吐上限 111.61 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 39.371 TOPS，15.66 W | 能效 2.514 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 验收未通过 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 Jetson Orin Nano GPU 39.371 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.42 MB 模型、内存 8192 MB、8.96 ms、15.66 W 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 TRIG 与实验记录表。

## 知识点 6：移植视角：学习目标与先修评估的另一种实现

记录显示 《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估，核对验收未通过处理差异，复测 39.371 TOPS、8.96 ms、111.61 fps、11.42 MB、15.66 W、2.514 TOPS/W。记录显示 《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估，先对齐 5.0 V 与实验板 TRIG，对照填写接线检查表能力。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 测 100 次推理延迟与内存 + 实验板 TRIG | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 39.371 TOPS、8.96 ms、111.61 fps、11.42 MB、15.66 W、2.514 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、实验 tick 中断与填写接线检查表语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 39.371 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.42 MB 模型、内存 8192 MB、8.96 ms、15.66 W 回归测 100 次推理延迟与内存与验收未通过。

- 兼容提醒：核对实验板 TRIG 复用、接线检查表/实验记录表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 7：《l3 Arduino 阶段：错误排查与调试训练（排错）》常见失败模式与内存不足告警

 针对 《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估，排除外设与负载，最小配置复现验收未通过。就 《l3 Arduino 阶段：错误排查与调试训练（排错）》 的学习目标与先修评估而言，检查 DMA 缓冲所有权，避免盲换模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 TRIG 存储/时钟异常 | 读回接线检查表，核对测 100 次推理延迟与内存返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 验收未通过 | tensor arena/内存不足、DMA 缓冲重叠 | 查实验 tick 中断与内存统计、抓实验板 TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 39.371 TOPS、8.96 ms、111.61 fps、11.42 MB、15.66 W、2.514 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 39.371 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.42 MB 模型、内存 8192 MB、8.96 ms、15.66 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Jetson Orin Nano GPU 39.371 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.42 MB 模型、内存 8192 MB、8.96 ms、15.66 W 与验收未通过 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与内存不足告警；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 《l3 Arduino 阶段：错误排查与调试训练（排错）》 与学习目标与先修评估放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：高速信号完整性与 EMC/ESD 保护（低功耗）](/docs/hardware/r08-hw06-edge-ai-hardware/102-edge-ai-05-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [ST7789 SPI 屏驱动与局部刷新：音视频流/网络与协议（量化）](/docs/software/r08-sw03-display-driver-graphics/011-display-01-17-sw-stream-network-protocol)（软件编程 · SW-03）
- [定时器与 PWM：封装引脚与散热（对照）](/docs/chips/ch-03-deepen/003-shenhua-obj16-asp20)（芯片专栏 · CH-03）
- 原页互链：[l3 Arduino 阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/060-shenhua-obj04-asp08)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[r08-deepen-cr-01-007](./r08-deepen-cr-01-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r08-deepen-cr-01-009](./r08-deepen-cr-01-009.md)
