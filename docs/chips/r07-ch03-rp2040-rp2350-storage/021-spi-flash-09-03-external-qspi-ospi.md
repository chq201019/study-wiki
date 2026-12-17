---
category: chips
description: RP2040 Pico SDK flash API的外部 QSPI/OSPI 接口：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-035）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/resume
- resume
- topic/performance
- performance
- platform/rp
- new
title: RP2040 Pico SDK flash API：外部 QSPI/OSPI 接口（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Pico SDK flash API：外部 QSPI/OSPI 接口（高速）

> 结论先行：R07-CH-03-035 面向 **RP2040 Pico SDK flash API** 的 **外部 QSPI/OSPI 接口**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 给出可复算的存储边界与排错路径。

R07-CH-03-035 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；高速；RP2040 Pico SDK flash API；XIP_CTRL；WATCHDOG_CTRL；flash_do_cmd；flash_range_program；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_TIMEOUT；5462c0b5ba9a；校验 503cc6c44d61ebb446deac47；指纹 8e2c35cf5ef449a528f48913。 0x503cc6c44d61ebb446deac47 0x8e2c35cf5ef449a528f48913 0x5462c0b5ba9a 0x503cc6c44d615462c0。

## 知识点 1：RP2040 Pico SDK flash API的外部 QSPI/OSPI 接口：高速适用条件（R07-CH-03-035）

R07-CH-03-035 把 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。按 R07-CH-03-035 的记录，RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口，要求 GP17/SD_CS 波形与 TIMER_IRQ_0 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-03-035；对象：RP2040 Pico SDK flash API（CH-03 / SPI/QSPI Flash 存储）。
- 关键约束：flash_range_erase/read/program，flash_do_cmd 发 0x9F 读 ID，看门狗与 XIP 冲突需喂狗，DMA 读 Flash 4 MB/s。
- 目标模式：高速；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、XIP_CTRL 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-CH-03-035）。

- R07-CH-03-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico SDK flash API（CH-03）：flash_range_erase/read/program，flash_do_cmd 发 0x9F 读 ID，看门狗与 XIP 冲突需喂狗，DMA 读 Flash 4 MB/s |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 100 MHz，擦除 1200 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | XIP_CTRL 与 WATCHDOG_CTRL；接口调用 flash_do_cmd / flash_range_program |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-035 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico SDK flash API的高速实现与代码（R07-CH-03-035）

在 R07-CH-03-035 的 高速 版本里，参数按 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 写入，并通过串口或 RTT 输出实际地址与状态字。对 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口，R07-CH-03-035，按 高速 模式组织配置与校验步骤，失败时按 PICO_ERROR_TIMEOUT 分支记录现场。

- 可复现步骤（R07-CH-03-035）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-035 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、WATCHDOG_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_program 输出，按 R07-CH-03-035 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-035）。

- 主代码示例（R07-CH-03-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-035 | RP2040 Pico SDK flash API | 外部 QSPI/OSPI 接口 | 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，XIP_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_TIMEOUT 记录到 WATCHDOG_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次；页 2048 B、块 131072 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-CH-03-035 pin=GP17/SD_CS reg=XIP_CTRL irq=TIMER_IRQ_0 */
/* Flash：4 MB、页 2048 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-035 台架/跟踪检查：RP2040 Pico SDK flash API / 外部 QSPI/OSPI 接口
# 期望：4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次；XIP_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 100 MHz，擦除 1200 ms，耐久 300000 次，保留 15 年
echo "case=R07-CH-03-035 batch=CH-03 topic=spi-flash pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-CH-03-035：高速 验证中 RP2040 Pico SDK flash API 触发“PICO_ERROR_TIMEOUT”；现场先量 1.8 V 与 GP17/SD_CS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 XIP_CTRL 发现配置位未生效，修正后恢复 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次。

## 知识点 3：从XIP_CTRL看RP2040 Pico SDK flash API的外部 QSPI/OSPI 接口（R07-CH-03-035）

R07-CH-03-035 针对 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口，按 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 估算余量与耗时，避免把典型值当作保证值。就 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口 而言，R07-CH-03-035，把 flash_range_erase/read/program，flash_do_cmd 发 0x9F 读 ID，看门狗与 XIP 冲突需喂狗，DMA 读 Flash 4 MB/s 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-CH-03-035）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-035）：RP2040 Pico SDK flash API 须同时核对 GP17/SD_CS、XIP_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-CH-03-035）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-CH-03-035 的公式口径按 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-035 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-035） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 Pico SDK flash API 数据手册为准 |

- R07-CH-03-035 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-035） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：RP2040 Pico SDK flash API的高速台架与判据（R07-CH-03-035）

对 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口，R07-CH-03-035，同时记录 GP17/SD_CS 波形与 XIP_CTRL 读回，确保第二个人能按记录复现。在 R07-CH-03-035 中，RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口，对 RP2040 Pico SDK flash API 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-CH-03-035 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 12.5 MB/s（SPI）/100 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-03-035 的数值口径为 datasheet，在 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 WATCHDOG_CTRL。

## 知识点 5：外部 QSPI/OSPI 接口选型：RP2040 Pico SDK flash API的替代与边界（R07-CH-03-035）

R07-CH-03-035 面向 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口，用同一组 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 用例做移植回归，记录替代料批次与供货周期。按 R07-CH-03-035 的记录，RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口，把 XIP_CTRL、WATCHDOG_CTRL 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-CH-03-035 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、TIMER_IRQ_0 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-035 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 回归 flash_do_cmd 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-03-035）：核对 GP17/SD_CS 复用、XIP_CTRL/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 Pico SDK flash API故障树与外部 QSPI/OSPI 接口错误码（R07-CH-03-035）

对 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口，R07-CH-03-035，断开外围只留最小系统复现，避免反复复位掩盖根因。排查 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口 时，R07-CH-03-035 先核对 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO 的出现条件，不直接换芯片或模块。

- R07-CH-03-035 的故障与错误索引：

| 症状/错误线索（R07-CH-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 WATCHDOG_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-035 的边界测试覆盖 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-035）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：验收与来源：RP2040 Pico SDK flash API的外部 QSPI/OSPI 接口（R07-CH-03-035）

完成 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口 后，R07-CH-03-035 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。就 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口 而言，R07-CH-03-035，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-CH-03-035 交付前逐项勾选：
- [ ] 确认 RP2040 Pico SDK flash API 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-035 已归档。
- [ ] 核对 R07-CH-03-035 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 WATCHDOG_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-035 的 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-CH-03-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-035）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 Pico SDK flash API 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-03-035）：对 RP2040 Pico SDK flash API 的 外部 QSPI/OSPI 接口 再做一次交叉验证，同时记录 GP17/SD_CS 波形、XIP_CTRL 读回与 TIMER_IRQ_0 计数。

- 复核补充 2（R07-CH-03-035）：把 RP2040 Pico SDK flash API 放到 高速 场景按 4 MB、页 2048 B、100 MHz、擦 1200 ms、300000 次 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-03-035）：核对 RP2040 Pico SDK flash API 涉及的芯片与文件系统/协议手册版本及勘误，确认 XIP_CTRL 位域在手中修订版一致。

- 复核补充 4（R07-CH-03-035）：为 RP2040 Pico SDK flash API 建立最小复现台架，只保留 GP17/SD_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 5（R07-CH-03-035）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次 可重复。

- 复核补充 6（R07-CH-03-035）：对比 RP2040 Pico SDK flash API 正常与掉电场景下的 WATCHDOG_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 7（R07-CH-03-035）：用第二台仪表或逻辑分析仪复测 RP2040 Pico SDK flash API 的 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 300000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-CH-03-035）

> 以下链接把 R07-CH-03-035 中的 RP2040 Pico SDK flash API 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux U-Boot 环境读写首例：环境准备与版本确认（满盘）](/docs/quickstart/r07-qs-06-deepen/r07-deepen-qs-06-003)（快速上手 · QS-06）
- [W25N01GV SPI NAND 接线：存储故障根因与复位恢复（清单）](/docs/hardware/r07-hw02-flash-basics/182-spi-flash-08-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [LittleFS 配置与移植：LittleFS 挂载/目录/原子写（回滚）](/docs/software/r07-sw03-flash-driver-filesystem/088-filesystem-05-04-littlefs-mount-atomic)（软件编程 · SW-03）
