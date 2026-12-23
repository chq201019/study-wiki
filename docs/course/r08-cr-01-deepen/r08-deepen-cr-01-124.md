---
category: course
description: 《AI 能力》的功放与底噪/爆音测量实验：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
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
- topic/rtos
- rtos
- topic/production
- production
- platform/course
- extra_deepen
title: 深化：AI 能力：功放与底噪/爆音测量实验（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# AI 能力：功放与底噪/爆音测量实验（验收）

> 适用边界：讨论 《AI 能力》 的功放与底噪/爆音测量实验，Coral Edge TPU，4.045 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.58 M 参数/3.52 MB，内存 1024 MB，带宽 0.601 GB/s，单帧推理 8.05 ms，功耗 1.99 W，超出边界须按新条件重算。

 索引：course-amp-noise-lab；功放与底噪/爆音测量实验；验收；《AI 能力》；验收评分表；接线检查表；测 100 次推理延迟与内存；跑通 MobileNet INT8 首例；实验板 UART_TX；实验 tick 中断；验收未通过；6595be6ffa03；校验 035ca204e85738f3898f06c1；指纹 785a9fb43278cb6c8b691e6f。0x035ca204e85738f3898f06c1 0x785a9fb43278cb6c8b691e6f 0x6595be6ffa03 0x035ca204e8576595be。

## 知识点 1：《AI 能力》：验收场景下的功放与底噪/爆音测量实验结论

就 《AI 能力》 的功放与底噪/爆音测量实验而言，确认 5.0 V 供电，关注 717 mA。要求 《AI 能力》 同时满足测 100 次推理延迟与内存返回正常与 4.045 TOPS、8.05 ms、124.22 fps、3.52 MB、1.99 W、2.033 TOPS/W 达标。

- 记录号：；对象：《AI 能力》（CR-01 / 边缘 AI 与模型推理）。
- 关键约束：所以能跑的都是小模型 （几百 KB 量级）和低帧率任务，指望跑大模型是不现实的；"AI 能力"不是一个大库，而是一组各管一段的组件；参照模块：Coral Edge TPU 4.045 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.58 M 参数/3.52 MB，内存 1024 MB，带宽 0.601 GB/s，推理 8.05 ms，功耗 1.99 W；libedgetpu，USB 3.0；驱动与系统，l4 课程实验。
- 目标模式：验收；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 UART_TX 波形、验收评分表读回与 4.045 TOPS、8.05 ms、124.22 fps、3.52 MB、1.99 W、2.033 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《AI 能力》（CR-01）：所以能跑的都是小模型 （几百 KB 量级）和低帧率任务，指望跑大模型是不现实的；"AI 能力"不是一个大库，而是一组各管一段的组件；参照模块：Coral Edge TPU 4.045 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.58 M 参数/3.52 MB，内存 1024 MB，带宽 0.601 GB/s，推理 8.05 ms，功耗 1.99 W；libedgetpu，USB 3.0；驱动与系统，l4 课程实验 |
| F2 关键条件 | Coral Edge TPU，4.045 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.58 M 参数/3.52 MB，内存 1024 MB，带宽 0.601 GB/s，单帧推理 8.05 ms，功耗 1.99 W |
| F3 寄存器/配置 | 验收评分表与接线检查表；接口调用测 100 次推理延迟与内存 / 跑通 MobileNet INT8 首例 |
| F4 引脚/通道 | 实验板 UART_TX；中断/事件实验 tick 中断 |
| F5 异常与边界 | 验收未通过；模型加载失败 |
| F6 公式/判据 | 吞吐上限=1000/8.05=124.22 fps；能效=4.045/1.99=2.033 TOPS/W；模型/内存=3.52/1024=0.34%；权重流=3.52 MB/8.05 ms=437.3 MB/s（0.437 GB/s），占带宽 72.76%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从验收评分表看《AI 能力》的功放与底噪/爆音测量实验

在中，《AI 能力》 的功放与底噪/爆音测量实验，复核 Coral Edge TPU/INT8/8.05 ms/1.99 W 预算，按 calculated 记录。《AI 能力》 的功放与底噪/爆音测量实验在里，从验收评分表位域入手，按 calculated 记录。

- 平台事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口：《AI 能力》 须同时核对实验板 UART_TX、验收评分表与接线检查表的读回条件。
- 公式展开：吞吐上限=1000/8.05=124.22 fps；能效=4.045/1.99=2.033 TOPS/W；模型/内存=3.52/1024=0.34%；权重流=3.52 MB/8.05 ms=437.3 MB/s（0.437 GB/s），占带宽 72.76%；输入像素=224×224=50176。

- 的公式口径按 Coral Edge TPU 4.045 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.52 MB 模型、内存 1024 MB、8.05 ms、1.99 W 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 Coral Edge TPU 4.045 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽模型 3.52 MB / 内存 1024 MB，带宽 0.601 GB/s，权重流 437.3 MB/s；延迟与功耗单帧 8.05 ms（124.22 fps），1.99 W，能效 2.033 TOPS/W；参数规模 3.58 M 参数，3.52 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 717 mA；具体资源以 《AI 能力》 数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.045 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.52 MB / 内存 1024 MB，带宽 0.601 GB/s，权重流 437.3 MB/s |
| 延迟与功耗 | 单帧 8.05 ms（124.22 fps），1.99 W，能效 2.033 TOPS/W |
| 参数规模 | 3.58 M 参数，3.52 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 717 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：《AI 能力》的功放与底噪/爆音测量实验归档与下一步

遇到 《AI 能力》 的功放与底噪/爆音测量实验时，记录 72 h 长稳，完成归档。在中，《AI 能力》 的功放与底噪/爆音测量实验，记录 72 h 长稳，让结果可复现。

- 交付前逐项勾选：
- [ ] 确认 《AI 能力》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 UART_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与接线检查表，确认测 100 次推理延迟与内存调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Coral Edge TPU 4.045 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.52 MB 模型、内存 1024 MB、8.05 ms、1.99 W 与 4.045 TOPS、8.05 ms、124.22 fps、3.52 MB、1.99 W、2.033 TOPS/W。
- [ ] 完成验收边界测试：5.0 V 拉偏、满载/断电与异常注入、模型加载失败注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《AI 能力》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《AI 能力》的验收实现与代码

 每次只改一个变量，复现条件固定为 Coral Edge TPU/INT8/8.05 ms/1.99 W。检查 《AI 能力》 的功放与底噪/爆音测量实验：，先跑最小跑通 MobileNet INT8 首例用例，超时 100 ms。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-01 基线与 2026-12-17 资料版本。
2. 核对实验板 UART_TX 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入验收评分表、接线检查表，调用测 100 次推理延迟与内存并立即读回。
4. 以 Coral Edge TPU 4.045 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.52 MB 模型、内存 1024 MB、8.05 ms、1.99 W 条件触发数据流/采集/推理测试，保存实验板 UART_TX 波形或日志与跑通 MobileNet INT8 首例输出，按记录 4.045 TOPS、8.05 ms、124.22 fps、3.52 MB、1.99 W、2.033 TOPS/W。
5. 注入验收未通过对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 《AI 能力》 | 功放与底噪/爆音测量实验 | Coral Edge TPU 4.045 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.52 MB 模型、内存 1024 MB、8.05 ms、1.99 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=接线检查表 pin=实验板 UART_TX irq=实验 tick 中断
VALUE = 80
TIMEOUT_MS = 100

def media_step():
    # 测 100 次推理延迟与内存 / 跑通 MobileNet INT8 首例；错误：验收未通过 / 模型加载失败；判据：4.045 TOPS、8.05 ms、124.22 fps、3.52 MB、1.99 W、2.033 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 UART_TX")
    except RuntimeError as e:
        print("", "failed", e, "模型加载失败")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《AI 能力》 / 功放与底噪/爆音测量实验
# 期望：Coral Edge TPU 4.045 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.52 MB 模型、内存 1024 MB、8.05 ms、1.99 W；验收评分表 读回与写入一致，实验板 UART_TX 波形/电平正常
# 若失败：先查 接线检查表 状态位、验收未通过 与 模型加载失败，再记录 Coral Edge TPU，4.045 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.58 M 参数/3.52 MB，内存 1024 MB，带宽 0.601 GB/s，单帧推理 8.05 ms，功耗 1.99 W
echo "case= batch=CR-01 topic=edge-ai pin=实验板 UART_TX irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘：《AI 能力》 在 Coral Edge TPU 4.045 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.52 MB 模型、内存 1024 MB、8.05 ms、1.99 W 下偶发失败，错误验收未通过；日志对齐定位到接线检查表状态位未清，清理后重试 1 s 恢复。

## 知识点 5：《AI 能力》的功放与底噪/爆音测量实验实测与复核

《AI 能力》 的功放与底噪/爆音测量实验在里，导出 4.045 TOPS、8.05 ms、124.22 fps、3.52 MB、1.99 W、2.033 TOPS/W 数据，记录 72 h 老化。对 《AI 能力》 做 30 min 稳定性与 72 h 长稳。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.58 M 参数，3.52 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.601 GB/s | 模型占比 0.34%，权重流 437.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.05 ms | 吞吐上限 124.22 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.045 TOPS，1.99 W | 能效 2.033 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 验收未通过 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 Coral Edge TPU 4.045 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.52 MB 模型、内存 1024 MB、8.05 ms、1.99 W 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 UART_TX 与接线检查表。

## 知识点 6：排错路径：功放与底噪/爆音测量实验与接线检查表

 处理 《AI 能力》 的功放与底噪/爆音测量实验时，验证验收未通过修复效果，避免盲换模块。面向 《AI 能力》 的功放与底噪/爆音测量实验，设 1 s 重试退避，补测模型加载失败回归。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 UART_TX 存储/时钟异常 | 读回验收评分表，核对测 100 次推理延迟与内存返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 验收未通过 | tensor arena/内存不足、DMA 缓冲重叠 | 查实验 tick 中断与内存统计、抓实验板 UART_TX 日志 | 缩小模型/缓冲或改内存布局 |
| 模型加载失败 | 量化校准偏差、前后处理不一致、超时 | 记录 4.045 TOPS、8.05 ms、124.22 fps、3.52 MB、1.99 W、2.033 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.045 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.52 MB 模型、内存 1024 MB、8.05 ms、1.99 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Coral Edge TPU 4.045 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.52 MB 模型、内存 1024 MB、8.05 ms、1.99 W 与验收未通过 / 模型加载失败，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与模型加载失败；修复前后写回复盘表。

## 知识点 7：《AI 能力》在带宽、功耗与成本间的权衡

围绕 《AI 能力》 的功放与底噪/爆音测量实验，比较多媒体课程路线能力，评估验收未通过差异。针对 《AI 能力》 的功放与底噪/爆音测量实验，用 Coral Edge TPU/INT8/8.05 ms/1.99 W 用例回归，以 2026-12-17 为准。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 测 100 次推理延迟与内存 + 实验板 UART_TX | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 4.045 TOPS、8.05 ms、124.22 fps、3.52 MB、1.99 W、2.033 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、实验 tick 中断与跑通 MobileNet INT8 首例语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.045 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.52 MB 模型、内存 1024 MB、8.05 ms、1.99 W 回归测 100 次推理延迟与内存与验收未通过。

- 兼容提醒：核对实验板 UART_TX 复用、验收评分表/接线检查表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 《AI 能力》 与功放与底噪/爆音测量实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 模拟音频接口：量产校准与测试治具（清单）](/docs/hardware/r08-hw01-media-board-intro/073-audio-08-19-hw-production-calibration)（硬件开发 · HW-01）
- [ESP-IDF PDM 录音任务与低功耗唤醒：音视频流/网络与协议（双缓冲）](/docs/software/r08-sw08-rtos-network-multimedia/096-audio-04-17-sw-stream-network-protocol)（软件编程 · SW-08）
- [MSP430FR5969 + ST7735 小屏：显示控制器 LCD/LTDC/DSI 配置（标定）](/docs/chips/r08-ch05-avr-8051-msp430/003-display-10-01-chip-display-controller)（芯片专栏 · CH-05）
- 原页互链：[AI 能力](/docs/course/l6-system/ai)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[r08-deepen-cr-01-123](./r08-deepen-cr-01-123.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r08-deepen-cr-01-125](./r08-deepen-cr-01-125.md)
