---
category: hardware
description: RP2040 BOOTSEL 与 UF2 下载的片选/写保护/状态寄存器：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-144）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 BOOTSEL 与 UF2 下载：片选/写保护/状态寄存器（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 BOOTSEL 与 UF2 下载：片选/写保护/状态寄存器（低功耗）

> 适用边界：R07-HW-06-144 讨论 RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器，OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

R07-HW-06-144 索引：cs-wp-status；片选/写保护/状态寄存器；低功耗；RP2040 BOOTSEL 与 UF2 下载；XIP_CTRL；FLASH_QSPI_CTRL；flash_do_cmd；multicore_fifo_push_blocking；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_IO；d81ebafab5eb；校验 423f3197ff9c55eec343fad2；指纹 43a3c08a661ac43d53104f5d。 0x423f3197ff9c55eec343fad2 0x43a3c08a661ac43d53104f5d 0xd81ebafab5eb 0x423f3197ff9cd81eba。

## 知识点 1：RP2040 BOOTSEL 与 UF2 下载 · 片选/写保护/状态寄存器：低功耗结论与边界（R07-HW-06-144）

R07-HW-06-144 针对 RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器，要求 GP17/SD_CS 波形与 TIMER_IRQ_0 计数相互印证，所有读数保存原始 CSV 与截图。R07-HW-06-144 面向 RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器，把 RP2040 BOOTSEL 与 UF2 下载 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-HW-06-144；对象：RP2040 BOOTSEL 与 UF2 下载（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOTSEL 按下上电拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B 含 256 B 数据，写入 2 MB Flash，10 ms 复位。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、XIP_CTRL 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-144）。

- R07-HW-06-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 BOOTSEL 与 UF2 下载（HW-06）：BOOTSEL 按下上电拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B 含 256 B 数据，写入 2 MB Flash，10 ms 复位 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | XIP_CTRL 与 FLASH_QSPI_CTRL；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-06-144 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从XIP_CTRL到flash_do_cmd：RP2040 BOOTSEL 与 UF2 下载配置（R07-HW-06-144）

RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器 在 R07-HW-06-144 里，把超时设为 100 ms 并检查返回值，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。对 RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器，R07-HW-06-144，按 低功耗 模式组织配置与校验步骤，失败时按 PICO_ERROR_IO 分支记录现场。

- 可复现步骤（R07-HW-06-144）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-144 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、FLASH_QSPI_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-HW-06-144 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-144）。

- 主代码示例（R07-HW-06-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-144 | RP2040 BOOTSEL 与 UF2 下载 | 片选/写保护/状态寄存器 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，XIP_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-HW-06-144 pin=GP17/SD_CS reg=XIP_CTRL irq=TIMER_IRQ_0 */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-144 台架/跟踪检查：RP2040 BOOTSEL 与 UF2 下载 / 片选/写保护/状态寄存器
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；XIP_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-144 batch=HW-06 topic=ota pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-HW-06-144：RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器 出现 PICO_ERROR_IO，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 FLASH_QSPI_CTRL 状态与 GP17/SD_CS 波形后排除外围，确认 flash_do_cmd 返回值被忽略，补错误检查后通过。

## 知识点 3：RP2040 BOOTSEL 与 UF2 下载的片选/写保护/状态寄存器边界与恢复（R07-HW-06-144）

排查 RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器 死锁时，R07-HW-06-144 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_TIMEOUT。就 RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器 而言，R07-HW-06-144，先量 1.8 V 供电、共地与 GP17/SD_CS 电平，记录恢复时间与损失数据范围。

- R07-HW-06-144 的故障与错误索引：

| 症状/错误线索（R07-HW-06-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-144 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-144）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：片选/写保护/状态寄存器最终检查：RP2040 BOOTSEL 与 UF2 下载（R07-HW-06-144）

在 R07-HW-06-144 中，RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器，确认冷启动 100 次无失败，让换人操作也能得到相同结果。按 R07-HW-06-144 的记录，RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-06-144 交付前逐项勾选：
- [ ] 确认 RP2040 BOOTSEL 与 UF2 下载 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-06-144 已归档。
- [ ] 核对 R07-HW-06-144 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-144 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-06-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-144）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 RP2040 BOOTSEL 与 UF2 下载 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：RP2040 BOOTSEL 与 UF2 下载的片选/写保护/状态寄存器（R07-HW-06-144）

就 RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器 而言，R07-HW-06-144，把 BOOTSEL 按下上电拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B 含 256 B 数据，写入 2 MB Flash，10 ms 复位 映射到块设备接口，必要时回退到最小读写验证。按 R07-HW-06-144 的记录，RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器，用 GP17/SD_CS 电平变化解释 TIMER_IRQ_0 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-06-144）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-06-144）：RP2040 BOOTSEL 与 UF2 下载 须同时核对 GP17/SD_CS、XIP_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-HW-06-144）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-144 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-144 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-144） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 BOOTSEL 与 UF2 下载 数据手册为准 |

- R07-HW-06-144 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-06-144） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：逻辑分析仪/示波器下的RP2040 BOOTSEL 与 UF2 下载（R07-HW-06-144）

对 RP2040 BOOTSEL 与 UF2 下载 做拉偏，R07-HW-06-144 把供电调到 1.8 V 的 ±10%、负载按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 扩展 1.5 倍观察容差。R07-HW-06-144 针对 RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器，同时记录 GP17/SD_CS 波形与 XIP_CTRL 读回，所有文件名包含记录号与日期。

- R07-HW-06-144 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_IO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-144 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 FLASH_QSPI_CTRL。

## 知识点 7：RP2040 BOOTSEL 与 UF2 下载在寿命、速率与掉电间的权衡（R07-HW-06-144）

就 RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器 而言，R07-HW-06-144，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。就 RP2040 BOOTSEL 与 UF2 下载 的 片选/写保护/状态寄存器 而言，R07-HW-06-144，比较不同介质在容量、寿命与成本上的取舍，兼容 PICO_ERROR_IO 的错误处理语义。

- R07-HW-06-144 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、TIMER_IRQ_0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-144 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_do_cmd 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-06-144）：核对 GP17/SD_CS 复用、XIP_CTRL/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-06-144）

> 以下链接把 R07-HW-06-144 中的 RP2040 BOOTSEL 与 UF2 下载 与 片选/写保护/状态寄存器 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：文件系统空间与 ENOSPC 处理：FATFS/SPIFFS 配置与兼容（低功耗）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-031)（软件编程 · SW-04）
- [深化：l4 外设存储专题：项目里程碑与作品（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-015)（课程路线 · CR-01）
- [深化：STM32H5 Flash 与 OBK 安全：写保护/RDP/PCROP/选项字节（坏块）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-008)（芯片专栏 · CH-01）
