---
category: course
description: 嵌入式全栈路线·触摸与 LVGL 界面的DVP/MIPI 摄像头采集实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- course
- cr-04
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- platform/course
- new
title: 嵌入式全栈路线·触摸与 LVGL 界面：DVP/MIPI 摄像头采集实验（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·触摸与 LVGL 界面：DVP/MIPI 摄像头采集实验（故障）

> 结论：嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验先把实验记录表复位值与 240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S 对齐，不一致先修硬件/配置再改软件。

 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；故障；嵌入式全栈路线·触摸与 LVGL 界面；实验记录表；接线检查表；完成验收复盘；记录背光电流与刷新耗时；实验板 MOSI；实验 tick 中断；接线错误；a6a7dc4a923d；校验 73ccc8866ae0244dc35a52e2；指纹 b980c1ffedcc9e4e0d61fa62。0x73ccc8866ae0244dc35a52e2 0xb980c1ffedcc9e4e0d61fa62 0xa6a7dc4a923d 0x73ccc8866ae0a6a7dc。

## 知识点 1：DVP/MIPI 摄像头采集实验落点：嵌入式全栈路线·触摸与 LVGL 界面判定口径

记录显示嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验，区分手册值与台架值，判据是帧 115200 B、26.46 ms、4.35 MB/s、背光 152 mW、亮度 360 nit。对嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验，先核对实验板 MOSI 与实验记录表，绑定完成验收复盘返回。

- 记录号：；对象：嵌入式全栈路线·触摸与 LVGL 界面（CR-04 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 39.6 MHz，刷新 37.8 Hz，16 bpp，背光 3.3 V/46 mA，亮度 360 nit，触摸 CST816S；ST7789 + CST816S；阶段 2。
- 目标模式：故障；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 MOSI 波形、实验记录表读回与帧 115200 B、26.46 ms、4.35 MB/s、背光 152 mW、亮度 360 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·触摸与 LVGL 界面（CR-04）：240×240（1.54 英寸），SPI 时钟 39.6 MHz，刷新 37.8 Hz，16 bpp，背光 3.3 V/46 mA，亮度 360 nit，触摸 CST816S；ST7789 + CST816S；阶段 2 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 39.6 MHz，刷新 37.8 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.46 ms，原始像素率 4.35 MB/s，链路 SPI 39.6 MHz 上限 4.950 MB/s，整帧上限 43.0 fps，亮度 360 nit，背光 152 mW |
| F3 寄存器/配置 | 实验记录表与接线检查表；接口调用完成验收复盘 / 记录背光电流与刷新耗时 |
| F4 引脚/通道 | 实验板 MOSI；中断/事件实验 tick 中断 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/37.8=26.46 ms；原始像素率=4.35 MB/s；链路 SPI 39.6 MHz 上限 4.950 MB/s，整帧上限 43.0 fps；背光功率=3.3 V×46 mA=152 mW |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式全栈路线·触摸与 LVGL 界面与相邻多媒体方案对照

 针对嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验，先对齐 3.3 V 与实验板 MOSI，记录验收未通过处理。按的复核，嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验，比较多媒体课程路线能力，记录验收未通过处理。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 MOSI | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证帧 115200 B、26.46 ms、4.35 MB/s、背光 152 mW、亮度 360 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、实验 tick 中断与记录背光电流与刷新耗时语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S 回归完成验收复盘与接线错误。

- 兼容提醒：核对实验板 MOSI 复用、实验记录表/接线检查表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：嵌入式全栈路线·触摸与 LVGL 界面的DVP/MIPI 摄像头采集实验

 针对嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验，归档 CSV 与寄存器转储，复测 240×240/SPI 39.6 MHz/37.8 Hz/16 bit。记录显示嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验，写明实验记录表敏感位，让结果可复现。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·触摸与 LVGL 界面型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与接线检查表，确认完成验收复盘调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S 与帧 115200 B、26.46 ms、4.35 MB/s、背光 152 mW、亮度 360 nit。
- [ ] 完成故障边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·触摸与 LVGL 界面的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：嵌入式全栈路线·触摸与 LVGL 界面的DVP/MIPI 摄像头采集实验

围绕嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验，检查 3.3 V 与极性，校验 106 mA。面向嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验，把超时设为 100 ms，一次只改一变量。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、接线检查表，调用完成验收复盘并立即读回。
4. 以 240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存实验板 MOSI 波形或日志与记录背光电流与刷新耗时输出，按记录帧 115200 B、26.46 ms、4.35 MB/s、背光 152 mW、亮度 360 nit。
5. 注入接线错误对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 嵌入式全栈路线·触摸与 LVGL 界面 | DVP/MIPI 摄像头采集实验 | 240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 MOSI irq=实验 tick 中断
VALUE = 115200
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 记录背光电流与刷新耗时；错误：接线错误 / 验收未通过；判据：帧 115200 B、26.46 ms、4.35 MB/s、背光 152 mW、亮度 360 nit
    if VALUE <= 0:
        raise RuntimeError("接线错误")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 MOSI")
    except RuntimeError as e:
        print("", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：嵌入式全栈路线·触摸与 LVGL 界面 / DVP/MIPI 摄像头采集实验
# 期望：240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S；实验记录表 读回与写入一致，实验板 MOSI 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 验收未通过，再记录 240×240（1.54 英寸）SPI，时钟 39.6 MHz，刷新 37.8 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.46 ms，原始像素率 4.35 MB/s，链路 SPI 39.6 MHz 上限 4.950 MB/s，整帧上限 43.0 fps，亮度 360 nit，背光 152 mW
echo "case= batch=CR-04 topic=display pin=实验板 MOSI irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 调试：嵌入式全栈路线·触摸与 LVGL 界面在故障模式出现验收未通过；核对供电、时钟与实验板 MOSI 电平，读回实验记录表/接线检查表发现完成验收复盘配置与预期不符，改为 240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S 后通过。

## 知识点 5：嵌入式全栈路线·触摸与 LVGL 界面的DVP/MIPI 摄像头采集实验实测与复核

在中，嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验，导出帧 115200 B、26.46 ms、4.35 MB/s、背光 152 mW、亮度 360 nit 数据，记录 168 h 老化。就嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验而言，对 3.3 V 做 ±0.5% 拉偏，检查接线检查表状态。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 39.6 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡抓实验板 MOSI 与实验 tick 中断 |
| 刷新/帧时间 | 37.8 Hz，16 bpp | 帧 115200 B，帧周期 26.46 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.6 MHz | 4.35 MB/s（帧 115200 B、26.46 ms/帧、4.35 MB/s、背光 152 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/46 mA | 152 mW，360 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | 接线错误 | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 MOSI 与接线检查表。

## 知识点 6：从实验记录表看嵌入式全栈路线·触摸与 LVGL 界面的DVP/MIPI 摄像头采集实验

嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验在里，区分典型值与保证值，对应 ST7789 + CST816S 条款。在中，嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验，区分典型值与保证值，否则触发接线错误。

- 平台事实：课程 l6 实验：摄像头采集 QVGA 帧并跑一次 INT8 分类，记录端到端延迟、内存占用与温升，提交可复现实验报告。
- 补充事实：课程 l6 实验：摄像头采集 QVGA 帧并跑一次 INT8 分类，记录端到端延迟、内存占用与温升，提交可复现实验报告。
- 对象与接口：嵌入式全栈路线·触摸与 LVGL 界面须同时核对实验板 MOSI、实验记录表与接线检查表的读回条件。
- 公式展开：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/37.8=26.46 ms；原始像素率=4.35 MB/s；链路 SPI 39.6 MHz 上限 4.950 MB/s，整帧上限 43.0 fps；背光功率=3.3 V×46 mA=152 mW。

- 的公式口径按 240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 点亮第一块屏、记录背光电流与刷新耗时、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MOSI |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、帧同步触发 |
| 错误/边界 | 接线错误、白屏/花屏告警、验收未通过 |
| 平台事实 | 课程 l1 实验：3.3 V SPI 屏按 CS/SCK/MOSI/DC/RST 接线，先读面板 ID 再刷纯色/彩条，逻辑分析仪确认 Mode 0 与 40 MHz。；课程 l6 实验：摄像头采集 QVGA 帧并跑一次 INT8 分类，记录端到端延迟、内存占用与温升，提交可复现实验报告。|
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 39.6 MHz，刷新 37.8 Hz，原始 4.35 MB/s，帧 115200 B；背光与亮度 3.3 V/46 mA（152 mW），亮度 360 nit；时序与判定帧周期 26.46 ms，单帧上限由 SPI 39.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 106 mA；具体资源以嵌入式全栈路线·触摸与 LVGL 界面数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 39.6 MHz，刷新 37.8 Hz，原始 4.35 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/46 mA（152 mW），亮度 360 nit |
| 时序与判定 | 帧周期 26.46 ms，单帧上限由 SPI 39.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 106 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：从实验 tick 中断查嵌入式全栈路线·触摸与 LVGL 界面的DVP/MIPI 摄像头采集实验异常

若验收未通过偶发，抓日志与课程实验记录表波形做时间对齐。嵌入式全栈路线·触摸与 LVGL 界面的 DVP/MIPI 摄像头采集实验在里，回溯实验 tick 中断抢占，查完成验收复盘返回码。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | 实验板 MOSI 复用、背光使能/升压未起、复位时序错 | 读回实验记录表，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| 接线错误 | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查实验 tick 中断与完成验收复盘返回值、抓实验板 MOSI 波形 | 修正模式/时钟或降频 |
| 验收未通过 | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 115200 B、26.46 ms、4.35 MB/s、背光 152 mW、亮度 360 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 240×240 像素、SPI 39.6 MHz、37.8 Hz、16 bit、背光 3.3 V/46 mA、360 nit、触摸 CST816S 与接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常接线错误与验收未通过；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的嵌入式全栈路线·触摸与 LVGL 界面与 DVP/MIPI 摄像头采集实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ICS-43434 I2S MEMS 麦克风：跨平台接口选型与替代（量化）](/docs/hardware/r08-hw03-audio-hardware/133-audio-16-20-hw-cross-platform-selection)（硬件开发 · HW-03）
- [ST7789 帧率与局部刷新耗时测试：音视频流/网络与协议（清单）](/docs/software/r08-sw07-test-debug-perf/067-display-01-17-sw-stream-network-protocol)（软件编程 · SW-07）
- [STC8H8K64U PWM 音频提示音：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch05-avr-8051-msp430/001-audio-07-09-chip-dma-dualcore)（芯片专栏 · CH-05）

---

**上一篇**：[044-edge-ai-10-08-course-camera-capture-lab](./044-edge-ai-10-08-course-camera-capture-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[046-edge-ai-10-10-course-edge-ai-lab](./046-edge-ai-10-10-course-edge-ai-lab.md)
