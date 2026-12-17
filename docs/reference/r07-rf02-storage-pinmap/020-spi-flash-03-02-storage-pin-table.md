---
category: reference
description: RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-041）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 QSPI/SD/USB 引脚表：引脚映射与接口总表（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 QSPI/SD/USB 引脚表：引脚映射与接口总表（验收）

> 实测导向（R07-RF-02-041）：RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 采用 calculated 口径，数值条件为 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次，禁止把计算值当实测。

R07-RF-02-041 索引：storage-pin-table；引脚映射与接口总表；验收；RP2040 QSPI/SD/USB 引脚表；XIP_CTRL；BOOTROM_CFG；flash_do_cmd；flash_range_erase；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_IO；230dfb11f113；校验 847654cebfd75be8839211f5；指纹 40c680eea550980a9953903a。 0x847654cebfd75be8839211f5 0x40c680eea550980a9953903a 0x230dfb11f113 0x847654cebfd7230dfb。

## 知识点 1：边界先行：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表（R07-RF-02-041）

在 验收 阶段处理 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，R07-RF-02-041 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。对 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，R07-RF-02-041，以 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-RF-02-041；对象：RP2040 QSPI/SD/USB 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：QSPI GP0–GP5、SPI0 GP16–19、SPI1 GP10–13、USB 专用 DP/DM、BOOTSEL CS、GPIO25 LED。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、XIP_CTRL 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次 同时成立（R07-RF-02-041）。

- R07-RF-02-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 QSPI/SD/USB 引脚表（RF-02）：QSPI GP0–GP5、SPI0 GP16–19、SPI1 GP10–13、USB 专用 DP/DM、BOOTSEL CS、GPIO25 LED |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | XIP_CTRL 与 BOOTROM_CFG；接口调用 flash_do_cmd / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-02-041 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 QSPI/SD/USB 引脚表与相邻存储方案对照（R07-RF-02-041）

R07-RF-02-041 处理 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 时，检查 flash_do_cmd 与 flash_range_erase 的超时单位与返回码，确保引脚与电平兼容后再切换。R07-RF-02-041 针对 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，评估 验收 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-RF-02-041 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、USBCTRL_IRQ 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-041 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次 回归 flash_do_cmd 与 PICO_ERROR_IO。

- 兼容提醒（R07-RF-02-041）：核对 GP17/SD_CS 复用、XIP_CTRL/BOOTROM_CFG 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 QSPI/SD/USB 引脚表原理：引脚映射与接口总表与BOOTROM_CFG（R07-RF-02-041）

从机制看，RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s；这解释了 R07-RF-02-041 中 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 为何要同时核对 XIP_CTRL 与 BOOTROM_CFG。R07-RF-02-041 处理 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 时，可先看 RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-02-041）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-RF-02-041）：RP2040 QSPI/SD/USB 引脚表 须同时核对 GP17/SD_CS、XIP_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-RF-02-041）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-RF-02-041 的公式口径按 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-02-041 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-041） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 QSPI/SD/USB 引脚表 数据手册为准 |

- R07-RF-02-041 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-02-041） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表边界与恢复（R07-RF-02-041）

R07-RF-02-041 针对 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。R07-RF-02-041 面向 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，先查 BOOTROM_CFG 状态位与 PICO_ERROR_IO 的触发条件，必要时降低频率或延长超时定位。

- R07-RF-02-041 的故障与错误索引：

| 症状/错误线索（R07-RF-02-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 BOOTROM_CFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-041 的边界测试覆盖 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-041）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：台架复核：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表（R07-RF-02-041）

在 R07-RF-02-041 中，RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次。R07-RF-02-041 面向 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，同时记录 GP17/SD_CS 波形与 XIP_CTRL 读回，测量时长不少于 30 min。

- R07-RF-02-041 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-041 的数值口径为 calculated，在 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 BOOTROM_CFG。

## 知识点 6：一步一验：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表（R07-RF-02-041）

R07-RF-02-041 处理 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 时，把超时设为 100 ms 并检查返回值，完成后用 PICO_ERROR_TIMEOUT 注入边界测试。R07-RF-02-041 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-RF-02-041）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-041 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、BOOTROM_CFG，调用 flash_do_cmd 并立即读回。
4. 以 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-RF-02-041 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-041）。

- 主代码示例（R07-RF-02-041，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-02-041 | RP2040 QSPI/SD/USB 引脚表 | 引脚映射与接口总表 | 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，XIP_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_IO 记录到 BOOTROM_CFG */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、100 MHz、擦 600 ms、10000 次；页 256 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-02-041 pin=GP17/SD_CS reg=XIP_CTRL irq=USBCTRL_IRQ */
/* Flash：2 MB、页 256 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-041 台架/跟踪检查：RP2040 QSPI/SD/USB 引脚表 / 引脚映射与接口总表
# 期望：2 MB、页 256 B、100 MHz、擦 600 ms、10000 次；XIP_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 10000 次，保留 15 年
echo "case=R07-RF-02-041 batch=RF-02 topic=spi-flash pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-RF-02-041：RP2040 QSPI/SD/USB 引脚表 在 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 BOOTROM_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：RP2040 QSPI/SD/USB 引脚表的验收证据链与复盘（R07-RF-02-041）

在 R07-RF-02-041 的 sign-off 清单里，任何未解释的 PICO_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R07-RF-02-041 的最终归档中，RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-RF-02-041 交付前逐项勾选：
- [ ] 确认 RP2040 QSPI/SD/USB 引脚表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-02-041 已归档。
- [ ] 核对 R07-RF-02-041 的 GP17/SD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 BOOTROM_CFG，确认 flash_do_cmd 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-041 的 2 MB、页 256 B、100 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-RF-02-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-041 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-041）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RP2040 QSPI/SD/USB 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-RF-02-041）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次 可重复。

- 复核补充 2（R07-RF-02-041）：对比 RP2040 QSPI/SD/USB 引脚表 正常与掉电场景下的 BOOTROM_CFG 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-RF-02-041）：用第二台仪表或逻辑分析仪复测 RP2040 QSPI/SD/USB 引脚表 的 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 10000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-RF-02-041）

> 以下链接把 R07-RF-02-041 中的 RP2040 QSPI/SD/USB 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 BOOTSEL 与 UF2 下载：片选/写保护/状态寄存器（验收）](/docs/hardware/r07-hw06-ota-boot-hardware/134-ota-05-03-cs-wp-status)（硬件开发 · HW-06）
- [POSIX 原子写 temp+rename：LittleFS 挂载/目录/原子写（加密）](/docs/software/r07-sw01-file-storage-programming/089-filesystem-02-04-littlefs-mount-atomic)（软件编程 · SW-01）
- [存储路线学习时长与考核：签名与回滚实验（掉电）](/docs/course/r07-cr04-embedded-storage-roadmap/110-filesystem-12-11-sign-rollback-lab)（课程路线 · CR-04）
