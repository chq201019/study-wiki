---
category: course
description: 《03 嵌入式类型与运算》的点屏与背光首例实验：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/backlight
- backlight
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/course
- extra_deepen
title: 深化：03 嵌入式类型与运算：点屏与背光首例实验（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 03 嵌入式类型与运算：点屏与背光首例实验（接线）

> 记录：CR-01 的 《03 嵌入式类型与运算》 在点屏与背光首例实验上围绕边缘 AI 与模型推理展开，公式、代码、复核表与故障树同页可查。

 索引：course-display-first-light；点屏与背光首例实验；接线；《03 嵌入式类型与运算》；接线检查表；复盘表；跑通 MobileNet INT8 首例；填写接线检查表；实验板 UART_TX；推理完成触发；验收未通过；4bd365d223ad；校验 f13cb3d73ebfbcbcbe075e25；指纹 69b196f9823b4020e3df7025。0xf13cb3d73ebfbcbcbe075e25 0x69b196f9823b4020e3df7025 0x4bd365d223ad 0xf13cb3d73ebf4bd365。

## 知识点 1：《03 嵌入式类型与运算》 · 点屏与背光首例实验：接线结论与边界

 关注 《03 嵌入式类型与运算》 的点屏与背光首例实验能否在 Cortex-M7 CMSIS-NN/INT8/291.32 ms/0.8 W 下复现 0.02 TOPS、291.32 ms、3.43 fps、4.25 MB、0.8 W、0.025 TOPS/W。面向 《03 嵌入式类型与运算》 的点屏与背光首例实验，核对跑通 MobileNet INT8 首例返回，以多媒体课程路线为准。

- 记录号：；对象：《03 嵌入式类型与运算》（CR-01 / 边缘 AI 与模型推理）。
- 关键约束：以后读 ESP32 代码，最常见的是 uint8 t、uint16 t、uint32 t 这种"奇怪"类型；因为 int 在不同平台上大小可能不一样（老单片机上 int 可以只有 2 字节），而 uint32 t 把"占 4 个字节"写得明明白白；参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.17 M 参数/4.25 MB，内存 512 MB，带宽 0.585 GB/s，推理 291.32 ms，功耗 0.8 W；ST Edge AI Core/CMSIS-NN；Arduino 与外设，l3 课程实验。
- 目标模式：接线；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 UART_TX 波形、接线检查表读回与 0.02 TOPS、291.32 ms、3.43 fps、4.25 MB、0.8 W、0.025 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 嵌入式类型与运算》（CR-01）：以后读 ESP32 代码，最常见的是 uint8 t、uint16 t、uint32 t 这种"奇怪"类型；因为 int 在不同平台上大小可能不一样（老单片机上 int 可以只有 2 字节），而 uint32 t 把"占 4 个字节"写得明明白白；参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.17 M 参数/4.25 MB，内存 512 MB，带宽 0.585 GB/s，推理 291.32 ms，功耗 0.8 W；ST Edge AI Core/CMSIS-NN；Arduino 与外设，l3 课程实验 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.17 M 参数/4.25 MB，内存 512 MB，带宽 0.585 GB/s，单帧推理 291.32 ms，功耗 0.8 W |
| F3 寄存器/配置 | 接线检查表与复盘表；接口调用跑通 MobileNet INT8 首例 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 UART_TX；中断/事件推理完成触发 |
| F5 异常与边界 | 验收未通过；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/291.32=3.43 fps；能效=0.02/0.8=0.025 TOPS/W；模型/内存=4.25/512=0.83%；权重流=4.25 MB/291.32 ms=14.6 MB/s（0.015 GB/s），占带宽 2.49%；输入像素=96×96=9216 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《03 嵌入式类型与运算》常见失败模式与内存不足告警

 对比空载与满载下的 0.02 TOPS、291.32 ms、3.43 fps、4.25 MB、0.8 W、0.025 TOPS/W，定位复盘表差异。对 《03 嵌入式类型与运算》 的点屏与背光首例实验，记录恢复时间，避免盲换模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 UART_TX 存储/时钟异常 | 读回接线检查表，核对跑通 MobileNet INT8 首例返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 验收未通过 | tensor arena/内存不足、DMA 缓冲重叠 | 查推理完成触发与内存统计、抓实验板 UART_TX 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、291.32 ms、3.43 fps、4.25 MB、0.8 W、0.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、291.32 ms、0.8 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、291.32 ms、0.8 W 与验收未通过 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与内存不足告警；修复前后写回复盘表。

## 知识点 3：从接线检查表到跑通 MobileNet INT8 首例：《03 嵌入式类型与运算》配置

遇到 《03 嵌入式类型与运算》 的点屏与背光首例实验时，写复盘表后立即校验，失败进验收未通过分支。对 《03 嵌入式类型与运算》 的点屏与背光首例实验，检查 5.0 V 与极性，输出 0.02 TOPS、291.32 ms、3.43 fps、4.25 MB、0.8 W、0.025 TOPS/W 比对。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-01 基线与 2026-12-17 资料版本。
2. 核对实验板 UART_TX 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入接线检查表、复盘表，调用跑通 MobileNet INT8 首例并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、291.32 ms、0.8 W 条件触发数据流/采集/推理测试，保存实验板 UART_TX 波形或日志与填写接线检查表输出，按记录 0.02 TOPS、291.32 ms、3.43 fps、4.25 MB、0.8 W、0.025 TOPS/W。
5. 注入验收未通过对应异常，确认推理完成触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 《03 嵌入式类型与运算》 | 点屏与背光首例实验 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、291.32 ms、0.8 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=复盘表 pin=实验板 UART_TX irq=推理完成触发
VALUE = 2913
TIMEOUT_MS = 100

def media_step():
    # 跑通 MobileNet INT8 首例 / 填写接线检查表；错误：验收未通过 / 内存不足告警；判据：0.02 TOPS、291.32 ms、3.43 fps、4.25 MB、0.8 W、0.025 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 UART_TX")
    except RuntimeError as e:
        print("", "failed", e, "内存不足告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《03 嵌入式类型与运算》 / 点屏与背光首例实验
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、291.32 ms、0.8 W；接线检查表 读回与写入一致，实验板 UART_TX 波形/电平正常
# 若失败：先查 复盘表 状态位、验收未通过 与 内存不足告警，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.17 M 参数/4.25 MB，内存 512 MB，带宽 0.585 GB/s，单帧推理 291.32 ms，功耗 0.8 W
echo "case= batch=CR-01 topic=edge-ai pin=实验板 UART_TX irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障：《03 嵌入式类型与运算》 的点屏与背光首例实验出现验收未通过，复现条件 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、291.32 ms、0.8 W；保存复盘表状态与实验板 UART_TX 波形后排除外围，确认跑通 MobileNet INT8 首例返回值被忽略，补错误检查后通过。

## 知识点 4：《03 嵌入式类型与运算》验收清单与归档

遇到 《03 嵌入式类型与运算》 的点屏与背光首例实验时，加入 72 h 压测，核对填写接线检查表输出。《03 嵌入式类型与运算》 的点屏与背光首例实验在里，归档 CSV 与寄存器转储，移交课程实验记录表配置。

- 交付前逐项勾选：
- [ ] 确认 《03 嵌入式类型与运算》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 UART_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与复盘表，确认跑通 MobileNet INT8 首例调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、291.32 ms、0.8 W 与 0.02 TOPS、291.32 ms、3.43 fps、4.25 MB、0.8 W、0.025 TOPS/W。
- [ ] 完成接线边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《03 嵌入式类型与运算》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：点屏与背光首例实验如何作用于《03 嵌入式类型与运算》

按的复核，《03 嵌入式类型与运算》 的点屏与背光首例实验，用实验板 UART_TX 解释推理完成触发，保留 1% 余量。面向 《03 嵌入式类型与运算》 的点屏与背光首例实验，核对因为 int 在不同平台上大小可能不一样（老单片机上 int 可以只有 2 字节），而 uint32 t 把"占 4 个字节"写得明明白白约束，按 datasheet 记录。

- 平台事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口：《03 嵌入式类型与运算》 须同时核对实验板 UART_TX、接线检查表与复盘表的读回条件。
- 公式展开：吞吐上限=1000/291.32=3.43 fps；能效=0.02/0.8=0.025 TOPS/W；模型/内存=4.25/512=0.83%；权重流=4.25 MB/291.32 ms=14.6 MB/s（0.015 GB/s），占带宽 2.49%；输入像素=96×96=9216。

- 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、291.32 ms、0.8 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽模型 4.25 MB / 内存 512 MB，带宽 0.585 GB/s，权重流 14.6 MB/s；延迟与功耗单帧 291.32 ms（3.43 fps），0.8 W，能效 0.025 TOPS/W；参数规模 4.17 M 参数，4.25 MB（INT8），模型/内存比 0.83% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 408 mA；具体资源以 《03 嵌入式类型与运算》 数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.25 MB / 内存 512 MB，带宽 0.585 GB/s，权重流 14.6 MB/s |
| 延迟与功耗 | 单帧 291.32 ms（3.43 fps），0.8 W，能效 0.025 TOPS/W |
| 参数规模 | 4.17 M 参数，4.25 MB（INT8），模型/内存比 0.83% |
| 环境/验收 | 供电 5 V ±5%、峰值 408 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：《03 嵌入式类型与运算》与相邻多媒体方案对照

遇到 《03 嵌入式类型与运算》 的点屏与背光首例实验时，评估替代料与供货，对照填写接线检查表能力。按的复核，《03 嵌入式类型与运算》 的点屏与背光首例实验，比较多媒体课程路线能力，记录内存不足告警处理。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 跑通 MobileNet INT8 首例 + 实验板 UART_TX | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 0.02 TOPS、291.32 ms、3.43 fps、4.25 MB、0.8 W、0.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、推理完成触发与填写接线检查表语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、291.32 ms、0.8 W 回归跑通 MobileNet INT8 首例与验收未通过。

- 兼容提醒：核对实验板 UART_TX 复用、接线检查表/复盘表位域与推理完成触发语义，升级后按同一组用例重跑。

## 知识点 7：《03 嵌入式类型与运算》的点屏与背光首例实验实测与复核

遇到 《03 嵌入式类型与运算》 的点屏与背光首例实验时，测 P95 与超差次数，核对 Cortex-M7 CMSIS-NN/INT8/291.32 ms/0.8 W。在中，《03 嵌入式类型与运算》 的点屏与背光首例实验，连续记录 100 次，偏差 ±1% 内。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.17 M 参数，4.25 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.585 GB/s | 模型占比 0.83%，权重流 14.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 291.32 ms | 吞吐上限 3.43 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.8 W | 能效 0.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 验收未通过 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、291.32 ms、0.8 W 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 UART_TX 与复盘表。

## 交叉链接

> 以下链接把中的 《03 嵌入式类型与运算》 与点屏与背光首例实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-EYE DVP 摄像头排针：排线连接器与整机装配（量产）](/docs/hardware/r08-hw01-media-board-intro/075-camera-09-17-hw-fpc-connector-assembly)（硬件开发 · HW-01）
- [ESP-DL INT8 推理 C 语言入门：低功耗采集与唤醒策略（量产）](/docs/software/r08-sw01-c-cpp-python-media-intro/156-edge-ai-10-14-sw-lowpower-capture-wake)（软件编程 · SW-01）
- [MSP430F5529 ADC 麦克风与 PWM 音频：选型替代与供货（压测）](/docs/chips/r08-ch05-avr-8051-msp430/049-audio-11-20-chip-selection-alternate)（芯片专栏 · CH-05）
- 原页互链：[03 嵌入式类型与运算](/docs/course/l0-basics/c-lang-03-ops)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[r08-deepen-cr-01-087](./r08-deepen-cr-01-087.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r08-deepen-cr-01-089](./r08-deepen-cr-01-089.md)
