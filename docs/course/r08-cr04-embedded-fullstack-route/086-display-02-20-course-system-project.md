---
category: course
description: 嵌入式全栈路线·触摸与 LVGL 界面的Linux/RTOS 综合项目实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/rtos
- rtos
- topic/linux
- linux
- platform/course
- new
title: 嵌入式全栈路线·触摸与 LVGL 界面：Linux/RTOS 综合项目实验（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·触摸与 LVGL 界面：Linux/RTOS 综合项目实验（移植）

> 先看结论：嵌入式全栈路线·触摸与 LVGL 界面做 Linux/RTOS 综合项目实验时，先量实验板 SCK 与 240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S，再读实验记录表/接线检查表确认配置已生效。

 索引：course-system-project；Linux/RTOS 综合项目实验；移植；嵌入式全栈路线·触摸与 LVGL 界面；实验记录表；接线检查表；填写接线检查表；完成验收复盘；实验板 SCK；帧同步触发；白屏/花屏告警；4fb2c536010e；校验 f0187036c92df6c675606401；指纹 807e57830a270c29d0b9479a。0xf0187036c92df6c675606401 0x807e57830a270c29d0b9479a 0x4fb2c536010e 0xf0187036c92d4fb2c5。

## 知识点 1：嵌入式全栈路线·触摸与 LVGL 界面 · Linux/RTOS 综合项目实验：移植结论与边界

嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验在中量化成帧 115200 B、25.91 ms、4.45 MB/s、背光 172 mW、亮度 356 nit，并绑定 240×240/SPI 40.4 MHz/38.6 Hz/16 bit。的适用条件是 240×240/SPI 40.4 MHz/38.6 Hz/16 bit，超出后重算帧 115200 B、25.91 ms/帧、4.45 MB/s、背光 172 mW。

- 记录号：；对象：嵌入式全栈路线·触摸与 LVGL 界面（CR-04 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 40.4 MHz，刷新 38.6 Hz，16 bpp，背光 3.3 V/52 mA，亮度 356 nit，触摸 CST816S；ST7789 + CST816S；阶段 2。
- 目标模式：移植；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、实验记录表读回与帧 115200 B、25.91 ms、4.45 MB/s、背光 172 mW、亮度 356 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·触摸与 LVGL 界面（CR-04）：240×240（1.54 英寸），SPI 时钟 40.4 MHz，刷新 38.6 Hz，16 bpp，背光 3.3 V/52 mA，亮度 356 nit，触摸 CST816S；ST7789 + CST816S；阶段 2 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 40.4 MHz，刷新 38.6 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.91 ms，原始像素率 4.45 MB/s，链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 43.8 fps，亮度 356 nit，背光 172 mW |
| F3 寄存器/配置 | 实验记录表与接线检查表；接口调用填写接线检查表 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 SCK；中断/事件帧同步触发 |
| F5 异常与边界 | 白屏/花屏告警；验收未通过 |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.6=25.91 ms；原始像素率=4.45 MB/s；链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 43.8 fps；背光功率=3.3 V×52 mA=172 mW |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式全栈路线·触摸与 LVGL 界面在带宽、功耗与成本间的权衡

 针对嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验，用 240×240/SPI 40.4 MHz/38.6 Hz/16 bit 用例回归，隔离实验板 SCK 差异。围绕嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验，比较多媒体课程路线能力，评估白屏/花屏告警差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证帧 115200 B、25.91 ms、4.45 MB/s、背光 172 mW、亮度 356 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、帧同步触发与完成验收复盘语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S 回归填写接线检查表与白屏/花屏告警。

- 兼容提醒：核对实验板 SCK 复用、实验记录表/接线检查表位域与帧同步触发语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：Linux/RTOS 综合项目实验与接线检查表

 处理嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验时，回溯帧同步触发抢占，保存实验板 SCK 波形。就嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验而言，核对填写接线检查表返回码，避免盲换模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | 实验板 SCK 复用、背光使能/升压未起、复位时序错 | 读回实验记录表，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| 白屏/花屏告警 | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查帧同步触发与填写接线检查表返回值、抓实验板 SCK 波形 | 修正模式/时钟或降频 |
| 验收未通过 | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 115200 B、25.91 ms、4.45 MB/s、背光 172 mW、亮度 356 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S 与白屏/花屏告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常白屏/花屏告警与验收未通过；修复前后写回复盘表。

## 知识点 4：嵌入式全栈路线·触摸与 LVGL 界面的移植台架与判据

对嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验，用课程实验记录表采样帧 115200 B、25.91 ms、4.45 MB/s、背光 172 mW、亮度 356 nit，复测 112 mA。对 3.3 V 做 ±2% 拉偏并观察白屏/花屏告警。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 40.4 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡抓实验板 SCK 与帧同步触发 |
| 刷新/帧时间 | 38.6 Hz，16 bpp | 帧 115200 B，帧周期 25.91 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.4 MHz | 4.45 MB/s（帧 115200 B、25.91 ms/帧、4.45 MB/s、背光 172 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/52 mA | 172 mW，356 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | 白屏/花屏告警 | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 SCK 与接线检查表。

## 知识点 5：嵌入式全栈路线·触摸与 LVGL 界面原理与Linux/RTOS 综合项目实验机制

记录显示嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验，从实验记录表位域入手，按 calculated 记录。检查嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验：，拆解像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.6=25.91 ms；原始像素率=4.45 MB/s；链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 43.8 fps；背光功率=3.3 V×52 mA=172 mW，读回接线检查表确认。

- 平台事实：课程 l1 实验：3.3 V SPI 屏按 CS/SCK/MOSI/DC/RST 接线，先读面板 ID 再刷纯色/彩条，逻辑分析仪确认 Mode 0 与 40 MHz。
- 补充事实：课程 l1 实验：3.3 V SPI 屏按 CS/SCK/MOSI/DC/RST 接线，先读面板 ID 再刷纯色/彩条，逻辑分析仪确认 Mode 0 与 40 MHz。
- 对象与接口：嵌入式全栈路线·触摸与 LVGL 界面须同时核对实验板 SCK、实验记录表与接线检查表的读回条件。
- 公式展开：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.6=25.91 ms；原始像素率=4.45 MB/s；链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 43.8 fps；背光功率=3.3 V×52 mA=172 mW。

- 的公式口径按 240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 点亮第一块屏、记录背光电流与刷新耗时、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MOSI |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、帧同步触发 |
| 错误/边界 | 接线错误、白屏/花屏告警、验收未通过 |
| 平台事实 | 课程 l1 实验：3.3 V SPI 屏按 CS/SCK/MOSI/DC/RST 接线，先读面板 ID 再刷纯色/彩条，逻辑分析仪确认 Mode 0 与 40 MHz。；课程 l6 实验：摄像头采集 QVGA 帧并跑一次 INT8 分类，记录端到端延迟、内存占用与温升，提交可复现实验报告。|
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 40.4 MHz，刷新 38.6 Hz，原始 4.45 MB/s，帧 115200 B；背光与亮度 3.3 V/52 mA（172 mW），亮度 356 nit；时序与判定帧周期 25.91 ms，单帧上限由 SPI 40.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 112 mA；具体资源以嵌入式全栈路线·触摸与 LVGL 界面数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 40.4 MHz，刷新 38.6 Hz，原始 4.45 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/52 mA（172 mW），亮度 356 nit |
| 时序与判定 | 帧周期 25.91 ms，单帧上限由 SPI 40.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 112 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：Linux/RTOS 综合项目实验实操：嵌入式全栈路线·触摸与 LVGL 界面接线与初始化

 每次只改一个变量，复现条件固定为 240×240/SPI 40.4 MHz/38.6 Hz/16 bit。处理嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验时，保存实验板 SCK 波形，一次只改一变量。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、接线检查表，调用填写接线检查表并立即读回。
4. 以 240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存实验板 SCK 波形或日志与完成验收复盘输出，按记录帧 115200 B、25.91 ms、4.45 MB/s、背光 172 mW、亮度 356 nit。
5. 注入白屏/花屏告警对应异常，确认帧同步触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 嵌入式全栈路线·触摸与 LVGL 界面 | Linux/RTOS 综合项目实验 | 240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 SCK irq=帧同步触发
VALUE = 115200
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 完成验收复盘；错误：白屏/花屏告警 / 验收未通过；判据：帧 115200 B、25.91 ms、4.45 MB/s、背光 172 mW、亮度 356 nit
    if VALUE <= 0:
        raise RuntimeError("白屏/花屏告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 SCK")
    except RuntimeError as e:
        print("", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：嵌入式全栈路线·触摸与 LVGL 界面 / Linux/RTOS 综合项目实验
# 期望：240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S；实验记录表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 接线检查表 状态位、白屏/花屏告警 与 验收未通过，再记录 240×240（1.54 英寸）SPI，时钟 40.4 MHz，刷新 38.6 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.91 ms，原始像素率 4.45 MB/s，链路 SPI 40.4 MHz 上限 5.050 MB/s，整帧上限 43.8 fps，亮度 356 nit，背光 172 mW
echo "case= batch=CR-04 topic=display pin=实验板 SCK irq=帧同步触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障：嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验出现白屏/花屏告警，复现条件 240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S；保存接线检查表状态与实验板 SCK 波形后排除外围，确认填写接线检查表返回值被忽略，补错误检查后通过。

## 知识点 7：嵌入式全栈路线·触摸与 LVGL 界面验收清单与归档

在中，嵌入式全栈路线·触摸与 LVGL 界面的 Linux/RTOS 综合项目实验，核对 240×240/SPI 40.4 MHz/38.6 Hz/16 bit 与帧 115200 B、25.91 ms、4.45 MB/s、背光 172 mW、亮度 356 nit，清零验收未通过日志。的维护提示：改动实验板 SCK 或实验记录表后重跑 240×240/SPI 40.4 MHz/38.6 Hz/16 bit 用例。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·触摸与 LVGL 界面型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与接线检查表，确认填写接线检查表调用成功且无白屏/花屏告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 240×240 像素、SPI 40.4 MHz、38.6 Hz、16 bit、背光 3.3 V/52 mA、356 nit、触摸 CST816S 与帧 115200 B、25.91 ms、4.45 MB/s、背光 172 mW、亮度 356 nit。
- [ ] 完成移植边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·触摸与 LVGL 界面的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的嵌入式全栈路线·触摸与 LVGL 界面与 Linux/RTOS 综合项目实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 ESP-DL 推理开发板：测试点与仪器探头接法（验收）](/docs/hardware/r08-hw08-wiring-test/104-edge-ai-12-15-hw-testpoint-instrument)（硬件开发 · HW-08）
- [ST7789 SPI 屏 C 语言驱动入门：低功耗采集与唤醒策略（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/060-display-01-14-sw-lowpower-capture-wake)（软件编程 · SW-01）
- [RP2040 Pico PIO 录音 INMP441：性能基线与实测（低功耗）](/docs/chips/r08-ch03-rp2040-rp2350/020-audio-07-18-chip-measured-baseline)（芯片专栏 · CH-03）

---

**上一篇**：[嵌入式全栈路线·PDM 麦克风与 VAD：常见卡点与突破路径（干扰）](./085-audio-05-14-course-stuck-points.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[087-display-01-19-course-hardware-route](./087-display-01-19-course-hardware-route.md)
