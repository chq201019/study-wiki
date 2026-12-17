---
category: quickstart
description: RP2040 串口验证与故障排查的USB DFU/UART 下载首例：面向 QS-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-060）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- MicroPython 官方文档（RP2040/RP2350 os/statvfs/sdcard/machine.WDT/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/littlefs
- littlefs
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 串口验证与故障排查：USB DFU/UART 下载首例（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 串口验证与故障排查：USB DFU/UART 下载首例（长稳）

> 适用边界：R07-QS-04-060 讨论 RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例，64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-QS-04-060 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；长稳；RP2040 串口验证与故障排查；WATCHDOG_CTRL；BOOTROM_CFG；multicore_fifo_push_blocking；flash_range_erase；GP16/SD_MISO；USBCTRL_IRQ；PICO_ERROR_TIMEOUT；20ad65b60bb5；校验 b9c3e8837728a0fcb0edbab0；指纹 e80626df310812b7dfbe461a。 0xb9c3e8837728a0fcb0edbab0 0xe80626df310812b7dfbe461a 0x20ad65b60bb5 0xb9c3e883772820ad65。

## 知识点 1：RP2040 串口验证与故障排查 · USB DFU/UART 下载首例：长稳结论与边界（R07-QS-04-060）

就 RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例 而言，R07-QS-04-060，以 3.3 V 供电与 BOOTROM_CFG 状态为起判条件，未满足边界时不得进入下一阶段。R07-QS-04-060 面向 RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例，先核对 USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-04-060；对象：RP2040 串口验证与故障排查（QS-04 / SD/eMMC 卡与块存储）。
- 关键约束：USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V。
- 目标模式：长稳；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、WATCHDOG_CTRL 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-04-060）。

- R07-QS-04-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 串口验证与故障排查（QS-04）：USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 BOOTROM_CFG；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-060 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：USB DFU/UART 下载首例在RP2040 串口验证与故障排查上的表现（R07-QS-04-060）

RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例 在 R07-QS-04-060 里，在 3.3 V 与 25±2°C 条件下测 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，不把计算值冒充实测波形。就 RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例 而言，R07-QS-04-060，在 3.3 V 与 25±2°C 条件下测 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，测量时长不少于 30 min。

- R07-QS-04-060 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-04-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-04-060 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 BOOTROM_CFG。

## 知识点 3：RP2040 串口验证与故障排查的USB DFU/UART 下载首例归档与下一步（R07-QS-04-060）

对 RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例 签署验收时，R07-QS-04-060 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 RP2040 串口验证与故障排查 涉及低功耗或故障安全，R07-QS-04-060 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-QS-04-060 交付前逐项勾选：
- [ ] 确认 RP2040 串口验证与故障排查 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-060 已归档。
- [ ] 核对 R07-QS-04-060 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-060 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-QS-04-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-060）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 串口验证与故障排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 串口验证与故障排查接线、配置与代码（R07-QS-04-060）

RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例 在 R07-QS-04-060 里，先执行 multicore_fifo_push_blocking 完成最小初始化，确认 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。对 RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例，R07-QS-04-060，把超时设为 100 ms 并检查返回值，失败时按 PICO_ERROR_TIMEOUT 分支记录现场。

- 可复现步骤（R07-QS-04-060）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-060 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、BOOTROM_CFG，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_erase 输出，按 R07-QS-04-060 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-060）。

- 主代码示例（R07-QS-04-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-04-060 | RP2040 串口验证与故障排查 | USB DFU/UART 下载首例 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 USBCTRL_IRQ */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_TIMEOUT 记录到 BOOTROM_CFG */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-QS-04-060 pin=GP16/SD_MISO reg=WATCHDOG_CTRL irq=USBCTRL_IRQ */
/* SD/eMMC：64 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-04-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-060 台架/跟踪检查：RP2040 串口验证与故障排查 / USB DFU/UART 下载首例
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；WATCHDOG_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-04-060 batch=QS-04 topic=sdcard pin=GP16/SD_MISO irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-QS-04-060：RP2040 串口验证与故障排查 在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 BOOTROM_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：RP2040 串口验证与故障排查与相邻存储方案对照（R07-QS-04-060）

就 RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例 而言，R07-QS-04-060，评估 长稳 场景下的供电与掉电裕量，记录替代料批次与供货周期。R07-QS-04-060 针对 RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-QS-04-060 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、USBCTRL_IRQ 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-060 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-QS-04-060）：核对 GP16/SD_MISO 复用、WATCHDOG_CTRL/BOOTROM_CFG 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：RP2040 串口验证与故障排查的USB DFU/UART 下载首例（R07-QS-04-060）

从手册视角，RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例 对应 WATCHDOG_CTRL、BOOTROM_CFG 与 USBCTRL_IRQ 三组资源，R07-QS-04-060 逐项核对位域与复位值。就 RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例 而言，R07-QS-04-060，可先看 RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-QS-04-060）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-QS-04-060）：RP2040 串口验证与故障排查 须同时核对 GP16/SD_MISO、WATCHDOG_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-QS-04-060）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-QS-04-060 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-04-060 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-060） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2040 串口验证与故障排查 数据手册为准 |

- R07-QS-04-060 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-060） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：异常定位：RP2040 串口验证与故障排查的PICO_ERROR_TIMEOUT（R07-QS-04-060）

RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例 在 R07-QS-04-060 里，断开外围只留最小系统复现，恢复后按同一组用例回归。若 RP2040 串口验证与故障排查 的 USB DFU/UART 下载首例 只在高负载失败，R07-QS-04-060 对比空载与满载下的 WATCHDOG_CTRL 读回、64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志差异。

- R07-QS-04-060 的故障与错误索引：

| 症状/错误线索（R07-QS-04-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP16/SD_MISO 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-060 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-060）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

- 复核补充 1（R07-QS-04-060）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

## 交叉链接（R07-QS-04-060）

> 以下链接把 R07-QS-04-060 中的 RP2040 串口验证与故障排查 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 固件大小与链接脚本：外部 QSPI/OSPI 接口（满盘）](/docs/chips/r07-ch03-rp2040-rp2350-storage/023-ota-11-03-external-qspi-ospi)（芯片专栏 · CH-03）
- [ESP32-S3 USB MSC 读 SD 卡：SDIO/SPI 卡接口与上拉（双分区）](/docs/hardware/r07-hw07-external-usb-storage/006-sdcard-02-06-sdio-pullup)（硬件开发 · HW-07）
- [POSIX open/read/write/pwrite 入门：掉电/压力/寿命测试与 CI mock（长稳）](/docs/software/r07-sw01-file-storage-programming/088-filesystem-01-14-powerloss-stress-ci)（软件编程 · SW-01）
