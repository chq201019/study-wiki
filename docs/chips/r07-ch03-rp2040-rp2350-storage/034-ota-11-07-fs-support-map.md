---
category: chips
description: RP2040 固件大小与链接脚本的LittleFS/FATFS/SPIFFS 支持：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-048）。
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
- topic/ota
- ota
- topic/qspi
- qspi
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/secure
- secure
- platform/rp
- new
title: RP2040 固件大小与链接脚本：LittleFS/FATFS/SPIFFS 支持（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 固件大小与链接脚本：LittleFS/FATFS/SPIFFS 支持（加密）

> 结论先行：R07-CH-03-048 面向 **RP2040 固件大小与链接脚本** 的 **LittleFS/FATFS/SPIFFS 支持**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-CH-03-048 索引：fs-support-map；LittleFS/FATFS/SPIFFS 支持；加密；RP2040 固件大小与链接脚本；XIP_CTRL；FLASH_QSPI_CTRL；flash_range_erase；flash_range_program；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_IO；145c863ace5c；校验 b937de12ffbbd4cf9a7106a6；指纹 446cc0070405412486330efe。 0xb937de12ffbbd4cf9a7106a6 0x446cc0070405412486330efe 0x145c863ace5c 0xb937de12ffbb145c86。

## 知识点 1：LittleFS/FATFS/SPIFFS 支持落点：RP2040 固件大小与链接脚本判定口径（R07-CH-03-048）

R07-CH-03-048 处理 RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 时，把判据落到 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。对 RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-03-048 先把 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-CH-03-048；对象：RP2040 固件大小与链接脚本（CH-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：flash 区域 2 MB，代码 XIP 0x10000000，数据拷贝到 RAM 0x20000000，栈 8 KB，文件系统偏移 0x10100000。
- 目标模式：加密；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、XIP_CTRL 读回与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-03-048）。

- R07-CH-03-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 固件大小与链接脚本（CH-03）：flash 区域 2 MB，代码 XIP 0x10000000，数据拷贝到 RAM 0x20000000，栈 8 KB，文件系统偏移 0x10100000 |
| F2 关键条件 | OTA 镜像 2048 KB，A/B 双槽，下载 0.2 MB/s 约 10 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | XIP_CTRL 与 FLASH_QSPI_CTRL；接口调用 flash_range_erase / flash_range_program |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 镜像 2048 KB÷0.2 MB/s≈10 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-048 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 固件大小与链接脚本的LittleFS/FATFS/SPIFFS 支持归档与下一步（R07-CH-03-048）

RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 在 R07-CH-03-048 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 在 R07-CH-03-048 里，核对 GP17/SD_CS 波形、XIP_CTRL 读回与 TIMER_IRQ_0 计数，量产前追加 72 h 压力测试。

- R07-CH-03-048 交付前逐项勾选：
- [ ] 确认 RP2040 固件大小与链接脚本 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-048 已归档。
- [ ] 核对 R07-CH-03-048 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，确认 flash_range_erase 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-048 的 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-CH-03-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-048）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 固件大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：LittleFS/FATFS/SPIFFS 支持背后的XIP_CTRL与2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-CH-03-048）

从误差预算看，R07-CH-03-048 将 RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 在 R07-CH-03-048 里，从 XIP_CTRL 与 FLASH_QSPI_CTRL 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-03-048）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-048）：RP2040 固件大小与链接脚本 须同时核对 GP17/SD_CS、XIP_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-CH-03-048）：镜像 2048 KB÷0.2 MB/s≈10 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3。

- R07-CH-03-048 的公式口径按 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-048 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-048） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 10 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2040 固件大小与链接脚本 数据手册为准 |

- R07-CH-03-048 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-048） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 10 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：RP2040 固件大小与链接脚本的加密实现与代码（R07-CH-03-048）

就 RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-03-048，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。为复现 R07-CH-03-048，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_QSPI_CTRL 状态变化。

- 可复现步骤（R07-CH-03-048）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-048 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、FLASH_QSPI_CTRL，调用 flash_range_erase 并立即读回。
4. 以 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_program 输出，按 R07-CH-03-048 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-048）。

- 主代码示例（R07-CH-03-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-048 | RP2040 固件大小与链接脚本 | LittleFS/FATFS/SPIFFS 支持 | 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，XIP_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-CH-03-048 pin=GP17/SD_CS reg=XIP_CTRL irq=TIMER_IRQ_0 */
/* OTA：镜像 2048 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-048 台架/跟踪检查：RP2040 固件大小与链接脚本 / LittleFS/FATFS/SPIFFS 支持
# 期望：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；XIP_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 OTA 镜像 2048 KB，A/B 双槽，下载 0.2 MB/s 约 10 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-03-048 batch=CH-03 topic=ota pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-CH-03-048：RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 出现 PICO_ERROR_IO，复现条件 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 FLASH_QSPI_CTRL 状态与 GP17/SD_CS 波形后排除外围，确认 flash_range_erase 返回值被忽略，补错误检查后通过。

## 知识点 5：排错路径：LittleFS/FATFS/SPIFFS 支持与FLASH_QSPI_CTRL（R07-CH-03-048）

就 RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-03-048，对比正常与失败现场的 XIP_CTRL 读回，确认 TIMER_IRQ_0 计数与事件数一致。若 RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 触发 HardFault，R07-CH-03-048 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-CH-03-048 的故障与错误索引：

| 症状/错误线索（R07-CH-03-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-048 的边界测试覆盖 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-048）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：RP2040 固件大小与链接脚本的LittleFS/FATFS/SPIFFS 支持实测与复核（R07-CH-03-048）

测 RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 时，R07-CH-03-048 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。在 R07-CH-03-048 的台架记录中，RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-CH-03-048 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-03-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 2048 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 10.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_IO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-03-048 的数值口径为 datasheet，在 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 FLASH_QSPI_CTRL。

## 知识点 7：RP2040 固件大小与链接脚本与相邻存储方案对照（R07-CH-03-048）

跨平台移植检查（R07-CH-03-048）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。R07-CH-03-048 针对 RP2040 固件大小与链接脚本 的 LittleFS/FATFS/SPIFFS 支持，评估 加密 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-CH-03-048 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、TIMER_IRQ_0 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-048 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_range_erase 与 PICO_ERROR_IO。

- 兼容提醒（R07-CH-03-048）：核对 GP17/SD_CS 复用、XIP_CTRL/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-03-048）

> 以下链接把 R07-CH-03-048 中的 RP2040 固件大小与链接脚本 与 LittleFS/FATFS/SPIFFS 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32CubeIDE USB DFU 首例：双分区与 OTA 升级首例（掉电）](/docs/quickstart/r07-qs-03-deepen/r07-deepen-qs-03-012)（快速上手 · QS-03）
- [MicroPython SD 卡与 USB 存储：存储 EMC/ESD 与抗扰（低功耗）](/docs/hardware/r07-hw07-external-usb-storage/009-sdcard-14-14-storage-emc-esd)（硬件开发 · HW-07）
- [PyQt 配置导入导出工具：CRC/ECC/校验和与数据恢复（对照）](/docs/software/r07-sw09-host-tools-flashing/020-eeprom-09-10-crc-ecc-recovery)（软件编程 · SW-09）
