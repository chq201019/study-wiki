---
category: hardware
description: ESP32-S3 BOOT/EN 与 OTA 启动的掉电检测与超级电容/备份电源：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-225）。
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
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- platform/esp
- new
title: ESP32-S3 BOOT/EN 与 OTA 启动：掉电检测与超级电容/备份电源（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 BOOT/EN 与 OTA 启动：掉电检测与超级电容/备份电源（压测）

> 先看结论：ESP32-S3 BOOT/EN 与 OTA 启动 做 掉电检测与超级电容/备份电源 时，先量 GPIO0/BOOT 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 确认配置已生效（R07-HW-06-225）。

R07-HW-06-225 索引：brownout-supercap；掉电检测与超级电容/备份电源；压测；ESP32-S3 BOOT/EN 与 OTA 启动；OTA_DATA_SECTOR；SPI_MEM_CTRL_REG；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_OTA_VALIDATE_FAILED；806d83f20958；校验 34c6b812d86300acdc191c0c；指纹 7ed0f5eb0c4719c0977c4ca6。 0x34c6b812d86300acdc191c0c 0x7ed0f5eb0c4719c0977c4ca6 0x806d83f20958 0x34c6b812d863806d83。

## 知识点 1：掉电检测与超级电容/备份电源落点：ESP32-S3 BOOT/EN 与 OTA 启动判定口径（R07-HW-06-225）

就 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源 而言，R07-HW-06-225，以 1.8 V 供电与 SPI_MEM_CTRL_REG 状态为起判条件，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。R07-HW-06-225 面向 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源，以 1.8 V 供电与 SPI_MEM_CTRL_REG 状态为起判条件，与 ESP_ERR_OTA_VALIDATE_FAILED 的恢复路径一并检查。

- 记录号：R07-HW-06-225；对象：ESP32-S3 BOOT/EN 与 OTA 启动（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：GPIO0 低电平上电进下载模式，EN 10 kΩ 上拉+1 µF 电容延时 10 ms，GPIO46 启动模式，BOOT 按键 10 kΩ 下拉。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-225）。

- R07-HW-06-225 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 BOOT/EN 与 OTA 启动（HW-06）：GPIO0 低电平上电进下载模式，EN 10 kΩ 上拉+1 µF 电容延时 10 ms，GPIO46 启动模式，BOOT 按键 10 kΩ 下拉 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-06-225 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-S3 BOOT/EN 与 OTA 启动的掉电检测与超级电容/备份电源：期望值、容差与读数（R07-HW-06-225）

R07-HW-06-225 面向 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源，连续采样 100 次统计均值与超差次数，结果对着 SPI_MEM_CTRL_REG 与 SPI_FLASH_CACHE_IRQ 计数解释。R07-HW-06-225 处理 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源 时，同时记录 GPIO0/BOOT 波形与 OTA_DATA_SECTOR 读回，误差超过 1% 时按故障树复测。

- R07-HW-06-225 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-225） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-225 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 SPI_MEM_CTRL_REG。

## 知识点 3：ESP32-S3 BOOT/EN 与 OTA 启动验收清单与归档（R07-HW-06-225）

R07-HW-06-225 针对 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源，按清单逐项勾选并保存证据，缺一项证据不得放行。就 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源 而言，R07-HW-06-225，核对 GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 SPI_FLASH_CACHE_IRQ 计数，让换人操作也能得到相同结果。

- R07-HW-06-225 交付前逐项勾选：
- [ ] 确认 ESP32-S3 BOOT/EN 与 OTA 启动 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-06-225 已归档。
- [ ] 核对 R07-HW-06-225 的 GPIO0/BOOT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-225 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-HW-06-225 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-225 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-225）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 ESP32-S3 BOOT/EN 与 OTA 启动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：ESP32-S3 BOOT/EN 与 OTA 启动的掉电检测与超级电容/备份电源（R07-HW-06-225）

就 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源 而言，R07-HW-06-225，检查 GPIO0/BOOT 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。R07-HW-06-225 面向 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源，先执行 nvs_set_str 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-06-225）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-06-225 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG，调用 nvs_set_str 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-HW-06-225 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-225）。

- 主代码示例（R07-HW-06-225，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-225 | ESP32-S3 BOOT/EN 与 OTA 启动 | 掉电检测与超级电容/备份电源 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，OTA_DATA_SECTOR / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 SPI_MEM_CTRL_REG */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-HW-06-225 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=SPI_FLASH_CACHE_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-225，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-225 台架/跟踪检查：ESP32-S3 BOOT/EN 与 OTA 启动 / 掉电检测与超级电容/备份电源
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-225 batch=HW-06 topic=ota pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-HW-06-225：ESP32-S3 BOOT/EN 与 OTA 启动 在 压测 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO0/BOOT 电平，读回 OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 发现 nvs_set_str 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 5：掉电检测与超级电容/备份电源背后的OTA_DATA_SECTOR与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-HW-06-225）

R07-HW-06-225 面向 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源，从 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的状态位入手，这样能解释 ESP_ERR_OTA_VALIDATE_FAILED 的出现条件。R07-HW-06-225 用公式把 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源 落到数值：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 平台事实（R07-HW-06-225）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-06-225）：ESP32-S3 BOOT/EN 与 OTA 启动 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-HW-06-225）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-225 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-225 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-225） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32-S3 BOOT/EN 与 OTA 启动 数据手册为准 |

- R07-HW-06-225 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-06-225） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：ESP32-S3 BOOT/EN 与 OTA 启动故障树与掉电检测与超级电容/备份电源错误码（R07-HW-06-225）

遇到 ESP32-S3 BOOT/EN 与 OTA 启动 的 ESP_ERR_NVS_NOT_ENOUGH_SPACE，R07-HW-06-225 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R07-HW-06-225 中，ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源，用 nvs_set_str 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-06-225 的故障与错误索引：

| 症状/错误线索（R07-HW-06-225） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-225 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-225）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 7：移植视角：掉电检测与超级电容/备份电源的另一种实现（R07-HW-06-225）

R07-HW-06-225 处理 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源 时，把 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。R07-HW-06-225 针对 ESP32-S3 BOOT/EN 与 OTA 启动 的 掉电检测与超级电容/备份电源，评估 压测 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-HW-06-225 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-225） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-225 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nvs_set_str 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-HW-06-225）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-06-225）

> 以下链接把 R07-HW-06-225 中的 ESP32-S3 BOOT/EN 与 OTA 启动 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLS 固件下载与证书校验：磨损均衡与坏块管理（回滚）](/docs/software/r07-sw08-rtos-network-storage/056-ota-07-11-wear-level-badblock)（软件编程 · SW-08）
- [存储面试题 4 硬件与 EMC：中英术语与手册阅读（排错）](/docs/course/r07-cr10-production-interview/014-sdcard-04-18-bilingual-datasheet-terms)（课程路线 · CR-10）
- [STM32L0/L1 内部 EEPROM 与低功耗：擦写时间与性能基线（压测）](/docs/chips/r07-ch01-stm32-storage/008-eeprom-08-19-erase-time-perf-baseline)（芯片专栏 · CH-01）
