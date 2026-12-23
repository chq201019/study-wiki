---
category: course
description: 嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-04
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
- topic/rtos
- rtos
- topic/linux
- linux
- platform/course
- new
title: 嵌入式全栈路线·Linux 视觉 AI 盒子：项目里程碑与作品交付（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·Linux 视觉 AI 盒子：项目里程碑与作品交付（低功耗）

> 实测导向：嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付采用 calculated 口径，数值条件为 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W，禁止把计算值当实测。

 索引：course-project-milestone；项目里程碑与作品交付；低功耗；嵌入式全栈路线·Linux 视觉 AI 盒子；接线检查表；验收评分表；完成验收复盘；测 100 次推理延迟与内存；实验板 UART_TX；推理完成触发；验收未通过；423f8ed26ecc；校验 d2e4b6586e76e3d166715bc9；指纹 965f0ce41e3f30678d2d4350。0xd2e4b6586e76e3d166715bc9 0x965f0ce41e3f30678d2d4350 0x423f8ed26ecc 0xd2e4b6586e76423f8e。

## 知识点 1：嵌入式全栈路线·Linux 视觉 AI 盒子：低功耗场景下的项目里程碑与作品交付结论

嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付在里，关注 1105 mA 峰值，核对实验板 UART_TX 波形。处理嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付时，核对完成验收复盘返回，关注 1105 mA。

- 记录号：；对象：嵌入式全栈路线·Linux 视觉 AI 盒子（CR-04 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.793 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.38 M 参数/7.65 MB，内存 2048 MB，带宽 9.735 GB/s，推理 36.28 ms，功耗 3.48 W；RKNN Toolkit2；阶段 9。
- 目标模式：低功耗；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 UART_TX 波形、接线检查表读回与 0.793 TOPS、36.28 ms、27.56 fps、7.65 MB、3.48 W、0.228 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·Linux 视觉 AI 盒子（CR-04）：RK3568 NPU 0.793 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.38 M 参数/7.65 MB，内存 2048 MB，带宽 9.735 GB/s，推理 36.28 ms，功耗 3.48 W；RKNN Toolkit2；阶段 9 |
| F2 关键条件 | RK3568 NPU，0.793 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.38 M 参数/7.65 MB，内存 2048 MB，带宽 9.735 GB/s，单帧推理 36.28 ms，功耗 3.48 W |
| F3 寄存器/配置 | 接线检查表与验收评分表；接口调用完成验收复盘 / 测 100 次推理延迟与内存 |
| F4 引脚/通道 | 实验板 UART_TX；中断/事件推理完成触发 |
| F5 异常与边界 | 验收未通过；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/36.28=27.56 fps；能效=0.793/3.48=0.228 TOPS/W；模型/内存=7.65/2048=0.37%；权重流=7.65 MB/36.28 ms=210.9 MB/s（0.211 GB/s），占带宽 2.17%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：项目里程碑与作品交付在嵌入式全栈路线·Linux 视觉 AI 盒子上的表现

 针对嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付，记录带宽与采样率，口径标 calculated。按的复核，嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付，核对数据手册/官方文档版本，保留原始 CSV。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.38 M 参数，7.65 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.735 GB/s | 模型占比 0.37%，权重流 210.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 36.28 ms | 吞吐上限 27.56 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.793 TOPS，3.48 W | 能效 0.228 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 验收未通过 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 UART_TX 与验收评分表。

## 知识点 3：嵌入式全栈路线·Linux 视觉 AI 盒子与相邻多媒体方案对照

 用同一组 RK3568 NPU/INT8/36.28 ms/3.48 W 用例回归完成验收复盘与测 100 次推理延迟与内存。围绕嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付，评估 5% 余量，记录内存不足告警处理。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 UART_TX | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 0.793 TOPS、36.28 ms、27.56 fps、7.65 MB、3.48 W、0.228 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、推理完成触发与测 100 次推理延迟与内存语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W 回归完成验收复盘与验收未通过。

- 兼容提醒：核对实验板 UART_TX 复用、接线检查表/验收评分表位域与推理完成触发语义，升级后按同一组用例重跑。

## 知识点 4：从接线检查表看嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付

 针对嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付，计算 0.793 TOPS、36.28 ms、27.56 fps、7.65 MB、3.48 W、0.228 TOPS/W 余量，与课程 l7 实验：把同一 ONNX 一致。遇到嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付时，复核 RK3568 NPU/INT8/36.28 ms/3.48 W 预算，读回验收评分表确认。

- 平台事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 对象与接口：嵌入式全栈路线·Linux 视觉 AI 盒子须同时核对实验板 UART_TX、接线检查表与验收评分表的读回条件。
- 公式展开：吞吐上限=1000/36.28=27.56 fps；能效=0.793/3.48=0.228 TOPS/W；模型/内存=7.65/2048=0.37%；权重流=7.65 MB/36.28 ms=210.9 MB/s（0.211 GB/s），占带宽 2.17%；输入像素=640×640=409600。

- 的公式口径按 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 RK3568 NPU 0.793 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽模型 7.65 MB / 内存 2048 MB，带宽 9.735 GB/s，权重流 210.9 MB/s；延迟与功耗单帧 36.28 ms（27.56 fps），3.48 W，能效 0.228 TOPS/W；参数规模 7.38 M 参数，7.65 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1105 mA；具体资源以嵌入式全栈路线·Linux 视觉 AI 盒子数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.793 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.65 MB / 内存 2048 MB，带宽 9.735 GB/s，权重流 210.9 MB/s |
| 延迟与功耗 | 单帧 36.28 ms（27.56 fps），3.48 W，能效 0.228 TOPS/W |
| 参数规模 | 7.38 M 参数，7.65 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1105 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：从接线检查表到完成验收复盘：嵌入式全栈路线·Linux 视觉 AI 盒子配置

 面向嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付，把超时设为 100 ms，一次只改一变量。按的复核，嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付，保存实验板 UART_TX 波形，保留内存不足告警现场。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 UART_TX 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入接线检查表、验收评分表，调用完成验收复盘并立即读回。
4. 以 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W 条件触发数据流/采集/推理测试，保存实验板 UART_TX 波形或日志与测 100 次推理延迟与内存输出，按记录 0.793 TOPS、36.28 ms、27.56 fps、7.65 MB、3.48 W、0.228 TOPS/W。
5. 注入验收未通过对应异常，确认推理完成触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 嵌入式全栈路线·Linux 视觉 AI 盒子 | 项目里程碑与作品交付 | RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=验收评分表 pin=实验板 UART_TX irq=推理完成触发
VALUE = 363
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 测 100 次推理延迟与内存；错误：验收未通过 / 内存不足告警；判据：0.793 TOPS、36.28 ms、27.56 fps、7.65 MB、3.48 W、0.228 TOPS/W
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
#  台架/跟踪检查：嵌入式全栈路线·Linux 视觉 AI 盒子 / 项目里程碑与作品交付
# 期望：RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W；接线检查表 读回与写入一致，实验板 UART_TX 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 内存不足告警，再记录 RK3568 NPU，0.793 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.38 M 参数/7.65 MB，内存 2048 MB，带宽 9.735 GB/s，单帧推理 36.28 ms，功耗 3.48 W
echo "case= batch=CR-04 topic=edge-ai pin=实验板 UART_TX irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘：嵌入式全栈路线·Linux 视觉 AI 盒子在 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W 下偶发失败，错误验收未通过；日志对齐定位到验收评分表状态位未清，清理后重试 1 s 恢复。

## 知识点 6：嵌入式全栈路线·Linux 视觉 AI 盒子：故障定位与保护动作

 的排查链：5.0 V→实验板 UART_TX→接线检查表→推理完成触发→0.793 TOPS、36.28 ms、27.56 fps、7.65 MB、3.48 W、0.228 TOPS/W。面向嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付，核对完成验收复盘返回码，恢复约 1 s。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 UART_TX 存储/时钟异常 | 读回接线检查表，核对完成验收复盘返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 验收未通过 | tensor arena/内存不足、DMA 缓冲重叠 | 查推理完成触发与内存统计、抓实验板 UART_TX 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 0.793 TOPS、36.28 ms、27.56 fps、7.65 MB、3.48 W、0.228 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W 与验收未通过 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与内存不足告警；修复前后写回复盘表。

## 知识点 7：验收与来源：嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付

围绕嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付，核对实验板 UART_TX 复用冲突，让结果可复现。记录显示嵌入式全栈路线·Linux 视觉 AI 盒子的项目里程碑与作品交付，建立 0.793 TOPS、36.28 ms、27.56 fps、7.65 MB、3.48 W、0.228 TOPS/W 月度回归，附验收未通过失败现场。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·Linux 视觉 AI 盒子型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 UART_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与验收评分表，确认完成验收复盘调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 2048 MB、36.28 ms、3.48 W 与 0.793 TOPS、36.28 ms、27.56 fps、7.65 MB、3.48 W、0.228 TOPS/W。
- [ ] 完成低功耗边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·Linux 视觉 AI 盒子的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的嵌入式全栈路线·Linux 视觉 AI 盒子与项目里程碑与作品交付放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Mega 2560：固件升级与量产部署（实战）：屏幕/功放/摄像头供电时序与散热（移植）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-027)（硬件开发 · HW-01）
- [Rust DVP 摄像头采集状态机：低功耗采集与唤醒策略（压测）](/docs/software/r08-sw02-rust-media-embedded/010-camera-09-14-sw-lowpower-capture-wake)（软件编程 · SW-02）
- [全志 H616 + LVDS 7 英寸屏：时钟树与像素/音频时钟（验收）](/docs/chips/r08-ch07-linux-soc-media/007-display-03-07-chip-clock-tree)（芯片专栏 · CH-07）

---

**上一篇**：[008-audio-12-11-course-ai-bench-lab](./008-audio-12-11-course-ai-bench-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[嵌入式全栈路线·DVP 摄像头采集：接口接线与电平检查实验（散热）](./010-camera-06-03-course-wiring-level-lab.md)
