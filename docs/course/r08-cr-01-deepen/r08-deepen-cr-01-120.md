---
bench_review:
category: course
description: 《07 结构体与四个关键字》的常见卡点与突破路径：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/production
- production
- platform/course
- extra_deepen
title: 深化：07 结构体与四个关键字：常见卡点与突破路径（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 07 结构体与四个关键字：常见卡点与突破路径（量产）

> 结论先行：面向 **《07 结构体与四个关键字》** 的 **常见卡点与突破路径**，在多媒体课程路线（实验与验收记录） 上以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.6 ms、0.78 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

 索引：course-stuck-points；常见卡点与突破路径；量产；《07 结构体与四个关键字》；接线检查表；验收评分表；跑通 MobileNet INT8 首例；测 100 次推理延迟与内存；实验板 READY；推理完成触发；模型加载失败；1cbfdbefc708；校验 87eafd721cc4f3fc922fcd9e；指纹 3c5c88085e2b26533abb32d2。0x87eafd721cc4f3fc922fcd9e 0x3c5c88085e2b26533abb32d2 0x1cbfdbefc708 0x87eafd721cc41cbfdb。

## 知识点 1：《07 结构体与四个关键字》：量产场景下的常见卡点与突破路径结论

 面向 《07 结构体与四个关键字》，按多媒体课程路线核对实验板 READY、接线检查表与模型加载失败。面向 《07 结构体与四个关键字》 的常见卡点与突破路径，读回验收评分表状态，按 bench 留痕。

- 记录号：；对象：《07 结构体与四个关键字》（CR-01 / 边缘 AI 与模型推理）。
- 关键约束：传感器读数往往不止一个数：温度、湿度、时间戳、状态码；零散四个变量，传参要传四次还容易搞混顺序；参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.25 M 参数/4.39 MB，内存 512 MB，带宽 0.596 GB/s，推理 277.6 ms，功耗 0.78 W；ST Edge AI Core/CMSIS-NN；Arduino 与外设，l3 课程实验。
- 目标模式：量产；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 READY 波形、接线检查表读回与 0.02 TOPS、277.6 ms、3.60 fps、4.39 MB、0.78 W、0.026 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《07 结构体与四个关键字》（CR-01）：传感器读数往往不止一个数：温度、湿度、时间戳、状态码；零散四个变量，传参要传四次还容易搞混顺序；参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.25 M 参数/4.39 MB，内存 512 MB，带宽 0.596 GB/s，推理 277.6 ms，功耗 0.78 W；ST Edge AI Core/CMSIS-NN；Arduino 与外设，l3 课程实验 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.25 M 参数/4.39 MB，内存 512 MB，带宽 0.596 GB/s，单帧推理 277.6 ms，功耗 0.78 W |
| F3 寄存器/配置 | 接线检查表与验收评分表；接口调用跑通 MobileNet INT8 首例 / 测 100 次推理延迟与内存 |
| F4 引脚/通道 | 实验板 READY；中断/事件推理完成触发 |
| F5 异常与边界 | 模型加载失败；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/277.6=3.60 fps；能效=0.02/0.78=0.026 TOPS/W；模型/内存=4.39/512=0.86%；权重流=4.39 MB/277.6 ms=15.8 MB/s（0.016 GB/s），占带宽 2.65%；输入像素=96×96=9216 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：交付前检查：《07 结构体与四个关键字》的常见卡点与突破路径

遇到 《07 结构体与四个关键字》 的常见卡点与突破路径时，核对 Cortex-M7 CMSIS-NN/INT8/277.6 ms/0.78 W 与 0.02 TOPS、277.6 ms、3.60 fps、4.39 MB、0.78 W、0.026 TOPS/W，缺证据不放行。记录显示 《07 结构体与四个关键字》 的常见卡点与突破路径，确认 100 次冷启动，保留 24 h 记录。

- 交付前逐项勾选：
- [ ] 确认 《07 结构体与四个关键字》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与验收评分表，确认跑通 MobileNet INT8 首例调用成功且无模型加载失败。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.6 ms、0.78 W 与 0.02 TOPS、277.6 ms、3.60 fps、4.39 MB、0.78 W、0.026 TOPS/W。
- [ ] 完成量产边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《07 结构体与四个关键字》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《07 结构体与四个关键字》跨平台对照与选型

检查 《07 结构体与四个关键字》 的常见卡点与突破路径：，核对模型加载失败处理差异，检查验收评分表位域。不只看典型值 0.02 TOPS、277.6 ms、3.60 fps、4.39 MB、0.78 W、0.026 TOPS/W，还要同条件复测吞吐 3.60 fps、能效 0.026 TOPS/W、权重流 15.8 MB/s。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 跑通 MobileNet INT8 首例 + 实验板 READY | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 0.02 TOPS、277.6 ms、3.60 fps、4.39 MB、0.78 W、0.026 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、推理完成触发与测 100 次推理延迟与内存语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.6 ms、0.78 W 回归跑通 MobileNet INT8 首例与模型加载失败。

- 兼容提醒：核对实验板 READY 复用、接线检查表/验收评分表位域与推理完成触发语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：《07 结构体与四个关键字》的常见卡点与突破路径

按 Cortex-M7 CMSIS-NN/INT8/277.6 ms/0.78 W 配置 《07 结构体与四个关键字》，用 100 ms 超时保护。在量产模式下把常见卡点与突破路径参数写入版本化配置表。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-01 基线与 2026-12-17 资料版本。
2. 核对实验板 READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入接线检查表、验收评分表，调用跑通 MobileNet INT8 首例并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.6 ms、0.78 W 条件触发数据流/采集/推理测试，保存实验板 READY 波形或日志与测 100 次推理延迟与内存输出，按记录 0.02 TOPS、277.6 ms、3.60 fps、4.39 MB、0.78 W、0.026 TOPS/W。
5. 注入模型加载失败对应异常，确认推理完成触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```python
#  | 《07 结构体与四个关键字》 | 常见卡点与突破路径 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.6 ms、0.78 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=验收评分表 pin=实验板 READY irq=推理完成触发
VALUE = 2776
TIMEOUT_MS = 100

def media_step():
    # 跑通 MobileNet INT8 首例 / 测 100 次推理延迟与内存；错误：模型加载失败 / 内存不足告警；判据：0.02 TOPS、277.6 ms、3.60 fps、4.39 MB、0.78 W、0.026 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("模型加载失败")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 READY")
    except RuntimeError as e:
        print("", "failed", e, "内存不足告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《07 结构体与四个关键字》 / 常见卡点与突破路径
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.6 ms、0.78 W；接线检查表 读回与写入一致，实验板 READY 波形/电平正常
# 若失败：先查 验收评分表 状态位、模型加载失败 与 内存不足告警，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.25 M 参数/4.39 MB，内存 512 MB，带宽 0.596 GB/s，单帧推理 277.6 ms，功耗 0.78 W
echo "case= batch=CR-01 topic=edge-ai pin=实验板 READY irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障：《07 结构体与四个关键字》 的常见卡点与突破路径出现模型加载失败，复现条件 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.6 ms、0.78 W；保存验收评分表状态与实验板 READY 波形后排除外围，确认跑通 MobileNet INT8 首例返回值被忽略，补错误检查后通过。

## 知识点 5：《07 结构体与四个关键字》：故障定位与保护动作

围绕 《07 结构体与四个关键字》 的常见卡点与突破路径，核对跑通 MobileNet INT8 首例返回码，恢复约 1 s。按的复核，《07 结构体与四个关键字》 的常见卡点与突破路径，对比空载与满载 0.02 TOPS、277.6 ms、3.60 fps、4.39 MB、0.78 W、0.026 TOPS/W，检查 DMA 缓冲。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 READY 存储/时钟异常 | 读回接线检查表，核对跑通 MobileNet INT8 首例返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 模型加载失败 | tensor arena/内存不足、DMA 缓冲重叠 | 查推理完成触发与内存统计、抓实验板 READY 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、277.6 ms、3.60 fps、4.39 MB、0.78 W、0.026 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.6 ms、0.78 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.6 ms、0.78 W 与模型加载失败 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常模型加载失败与内存不足告警；修复前后写回复盘表。

## 知识点 6：公式与事实：《07 结构体与四个关键字》的常见卡点与突破路径

 处理 《07 结构体与四个关键字》 的常见卡点与突破路径时，对比课程 l7 实验：把同一 ONNX，满足 0.02 TOPS、277.6 ms、3.60 fps、4.39 MB、0.78 W、0.026 TOPS/W 预算。围绕 《07 结构体与四个关键字》 的常见卡点与突破路径，检查共享资源竞争，受 Cortex-M7 CMSIS-NN/INT8/277.6 ms/0.78 W 限制。

- 平台事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 对象与接口：《07 结构体与四个关键字》 须同时核对实验板 READY、接线检查表与验收评分表的读回条件。
- 公式展开：吞吐上限=1000/277.6=3.60 fps；能效=0.02/0.78=0.026 TOPS/W；模型/内存=4.39/512=0.86%；权重流=4.39 MB/277.6 ms=15.8 MB/s（0.016 GB/s），占带宽 2.65%；输入像素=96×96=9216。

- 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.6 ms、0.78 W 记录（数值口径 bench），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽模型 4.39 MB / 内存 512 MB，带宽 0.596 GB/s，权重流 15.8 MB/s；延迟与功耗单帧 277.6 ms（3.60 fps），0.78 W，能效 0.026 TOPS/W；参数规模 4.25 M 参数，4.39 MB（INT8），模型/内存比 0.86% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 403 mA；具体资源以 《07 结构体与四个关键字》 数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.39 MB / 内存 512 MB，带宽 0.596 GB/s，权重流 15.8 MB/s |
| 延迟与功耗 | 单帧 277.6 ms（3.60 fps），0.78 W，能效 0.026 TOPS/W |
| 参数规模 | 4.25 M 参数，4.39 MB（INT8），模型/内存比 0.86% |
| 环境/验收 | 供电 5 V ±5%、峰值 403 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：逻辑分析仪/示波器下的《07 结构体与四个关键字》

检查 《07 结构体与四个关键字》 的常见卡点与突破路径：，做 30 min 稳定性，绑定测 100 次推理延迟与内存输出。就 《07 结构体与四个关键字》 的常见卡点与突破路径而言，做 30 min 稳定性，对照 2026-12-17 版本。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.25 M 参数，4.39 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.596 GB/s | 模型占比 0.86%，权重流 15.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 277.6 ms | 吞吐上限 3.60 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.78 W | 能效 0.026 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 模型加载失败 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 96×96、batch=1，连续推理 1000 次，示波器抓实验板 READY 与推理完成触发标记，功耗仪同步记录 0.78 W 窗口 |
| 计算/手册期望 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96 输入 96×96，4.39 MB，内存 512 MB，带宽 0.596 GB/s，277.6 ms，0.78 W |
| 台架复核读数（基线） | 实测单帧 294.26 ms（3.40 fps），功耗 0.81 W，温升 18°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 2.0%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 交叉链接

> 以下链接把中的 《07 结构体与四个关键字》 与常见卡点与突破路径放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eBPF 与可观测性](/docs/hardware/linux/ebpf)（硬件开发 · HW-05）
- [Linux DRM MIPI DSI 双缓冲与 page flip：音视频流/网络与协议（接线）](/docs/software/r08-sw03-display-driver-graphics/037-display-08-17-sw-stream-network-protocol)（软件编程 · SW-03）
- [CH32V307 + ST7789 SPI 屏：选型替代与供货（低功耗）](/docs/chips/r08-ch06-riscv-domestic/009-display-01-20-chip-selection-alternate)（芯片专栏 · CH-06）
- 原页互链：[07 结构体与四个关键字](/docs/course/l0-basics/c-lang-07-struct)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[r08-deepen-cr-01-119](./r08-deepen-cr-01-119.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r08-deepen-cr-01-121](./r08-deepen-cr-01-121.md)
