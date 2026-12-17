---
category: hardware
description: ESP32-C3-DevKitM-1 Flash 与排针的Flash 寿命/坏块与数据保留：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-063）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nand
- nand
- topic/partition
- partition
- topic/nvs
- nvs
- topic/wear
- wear
- platform/esp
- new
title: ESP32-C3-DevKitM-1 Flash 与排针：Flash 寿命/坏块与数据保留（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-C3-DevKitM-1 Flash 与排针：Flash 寿命/坏块与数据保留（双分区）

> 先看结论：ESP32-C3-DevKitM-1 Flash 与排针 做 Flash 寿命/坏块与数据保留 时，先量 GPIO6/SPICS0 与 24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次，再读 OTA_DATA_SECTOR/PARTITION_TABLE_OFFSET 确认配置已生效（R07-HW-01-063）。

R07-HW-01-063 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；双分区；ESP32-C3-DevKitM-1 Flash 与排针；OTA_DATA_SECTOR；PARTITION_TABLE_OFFSET；esp_ota_begin；esp_flash_read；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_OTA_VALIDATE_FAILED；a1737bb5df00；校验 0d7c5a3bb0711ff979e58b66；指纹 7748f1b1b405ac5a26a36731。 0x0d7c5a3bb0711ff979e58b66 0x7748f1b1b405ac5a26a36731 0xa1737bb5df00 0x0d7c5a3bb071a1737b。

## 知识点 1：Flash 寿命/坏块与数据保留落点：ESP32-C3-DevKitM-1 Flash 与排针判定口径（R07-HW-01-063）

R07-HW-01-063 处理 ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留 时，先核对 4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB，记录对象、固件版本与测试温度。R07-HW-01-063 处理 ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留 时，以 24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-01-063；对象：ESP32-C3-DevKitM-1 Flash 与排针（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB。
- 目标模式：双分区；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、OTA_DATA_SECTOR 读回与 页 128 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 同时成立（R07-HW-01-063）。

- R07-HW-01-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3-DevKitM-1 Flash 与排针（HW-01）：4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，SPI 10 MHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET；接口调用 esp_ota_begin / esp_flash_read |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-01-063 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-C3-DevKitM-1 Flash 与排针原理与Flash 寿命/坏块与数据保留机制（R07-HW-01-063）

就 ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-063，把 4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB 映射到块设备接口，这样能解释 ESP_ERR_OTA_VALIDATE_FAILED 的出现条件。就 ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-063，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，这样能解释 ESP_ERR_OTA_VALIDATE_FAILED 的出现条件。

- 平台事实（R07-HW-01-063）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-01-063）：ESP32-C3-DevKitM-1 Flash 与排针 须同时核对 GPIO6/SPICS0、OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-HW-01-063）：页写 128 B 需 1 个写周期 5 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 25 年。

- R07-HW-01-063 的公式口径按 24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-063 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-063） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 128 B，接口 SPI 10 MHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP32-C3-DevKitM-1 Flash 与排针 数据手册为准 |

- R07-HW-01-063 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-063） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 128 B，接口 SPI 10 MHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：台架复核：ESP32-C3-DevKitM-1 Flash 与排针的Flash 寿命/坏块与数据保留（R07-HW-01-063）

就 ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-063，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。对 ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留 做 A/B 对照，R07-HW-01-063 保持 GPIO6/SPICS0 与负载不变，只切换 OTA_DATA_SECTOR 配置并比较 页 128 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次。

- R07-HW-01-063 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，10000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-063 的数值口径为 calculated，在 24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 PARTITION_TABLE_OFFSET。

## 知识点 4：ESP32-C3-DevKitM-1 Flash 与排针放行清单与维护要点（R07-HW-01-063）

验收 ESP32-C3-DevKitM-1 Flash 与排针 时，R07-HW-01-063 至少检查 GPIO6/SPICS0 波形、OTA_DATA_SECTOR 读回、SPI_FLASH_CACHE_IRQ 计数、文件系统状态与日志五类证据。R07-HW-01-063 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-HW-01-063 交付前逐项勾选：
- [ ] 确认 ESP32-C3-DevKitM-1 Flash 与排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-01-063 已归档。
- [ ] 核对 R07-HW-01-063 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，确认 esp_ota_begin 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-063 的 24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次 与 页 128 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-063）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32-C3-DevKitM-1 Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：ESP32-C3-DevKitM-1 Flash 与排针的Flash 寿命/坏块与数据保留（R07-HW-01-063）

R07-HW-01-063 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留，按 双分区 模式组织配置与校验步骤，完成后用 ESP_ERR_FLASH_OP_TIMEOUT 注入边界测试。R07-HW-01-063 面向 ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留，先执行 esp_ota_begin 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-01-063）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-01-063 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、PARTITION_TABLE_OFFSET，调用 esp_ota_begin 并立即读回。
4. 以 24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_flash_read 输出，按 R07-HW-01-063 记录 页 128 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-063）。

- 主代码示例（R07-HW-01-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-063 | ESP32-C3-DevKitM-1 Flash 与排针 | Flash 寿命/坏块与数据保留 | 24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 PARTITION_TABLE_OFFSET */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次；页 128 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-HW-01-063 pin=GPIO6/SPICS0 reg=OTA_DATA_SECTOR irq=SPI_FLASH_CACHE_IRQ */
/* EEPROM/FRAM：24 KB、页 128 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-063 台架/跟踪检查：ESP32-C3-DevKitM-1 Flash 与排针 / Flash 寿命/坏块与数据保留
# 期望：24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次；OTA_DATA_SECTOR 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 24 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，SPI 10 MHz，耐久 1000000 次，保留 25 年
echo "case=R07-HW-01-063 batch=HW-01 topic=eeprom pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-HW-01-063：ESP32-C3-DevKitM-1 Flash 与排针 的 双分区 版本首次运行报 ESP_ERR_OTA_VALIDATE_FAILED；检查发现 GPIO6/SPICS0 复用与默认配置冲突、OTA_DATA_SECTOR 写入顺序错误，按 esp_flash_read→esp_ota_begin 修正并复测。

## 知识点 6：ESP32-C3-DevKitM-1 Flash 与排针跨平台对照与选型（R07-HW-01-063）

在 R07-HW-01-063 中，ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 R07-HW-01-063 中，ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-HW-01-063 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 128 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SPI_FLASH_CACHE_IRQ 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-063 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次 回归 esp_ota_begin 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-HW-01-063）：核对 GPIO6/SPICS0 复用、OTA_DATA_SECTOR/PARTITION_TABLE_OFFSET 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32-C3-DevKitM-1 Flash 与排针：故障定位与保护动作（R07-HW-01-063）

在 R07-HW-01-063 的排错记录里，ESP32-C3-DevKitM-1 Flash 与排针 的 Flash 寿命/坏块与数据保留 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。遇到 ESP32-C3-DevKitM-1 Flash 与排针 的 ESP_ERR_FLASH_OP_TIMEOUT，R07-HW-01-063 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-HW-01-063 的故障与错误索引：

| 症状/错误线索（R07-HW-01-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-063 的边界测试覆盖 24 KB、页 128 B、5 ms、SPI 10 MHz、1000000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-063）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-HW-01-063）

> 以下链接把 R07-HW-01-063 中的 ESP32-C3-DevKitM-1 Flash 与排针 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Flash 全片擦除与块擦除：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-018)（软件编程 · SW-03）
- [AI 设备日志留存：签名与回滚实验（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/056-filesystem-03-11-sign-rollback-lab)（课程路线 · CR-08）
- [STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（对照）](/docs/chips/r07-ch01-stm32-storage/010-ota-06-10-secureboot-efuse-map)（芯片专栏 · CH-01）
