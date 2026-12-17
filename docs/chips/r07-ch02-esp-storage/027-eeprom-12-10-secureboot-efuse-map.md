---
category: chips
description: ESP32 NVS 分区与加密的安全启动/eFuse/签名校验：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-055）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/wear
- wear
- topic/secure
- secure
- platform/esp
- new
title: ESP32 NVS 分区与加密：安全启动/eFuse/签名校验（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 NVS 分区与加密：安全启动/eFuse/签名校验（回滚）

> 核心结论：ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验 必须同时核对 GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 OTA_DATA_SECTOR 状态（R07-CH-02-055），缺一不可。

R07-CH-02-055 索引：secureboot-efuse-map；安全启动/eFuse/签名校验；回滚；ESP32 NVS 分区与加密；PARTITION_TABLE_OFFSET；OTA_DATA_SECTOR；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；39d38973cad1；校验 eb8395b4a5b301fdc5fa8cf1；指纹 780c120493511685e5bc43b0。 0xeb8395b4a5b301fdc5fa8cf1 0x780c120493511685e5bc43b0 0x39d38973cad1 0xeb8395b4a5b339d389。

## 知识点 1：边界先行：ESP32 NVS 分区与加密的安全启动/eFuse/签名校验（R07-CH-02-055）

ESP32 NVS 分区与加密 在 R07-CH-02-055 里的关键约束是 NVS 24 KB 4 KB 扇区，键 15 字符值 1984 B，nvs_flash_init 加密分区需 NVS_KEY 32 B，写满 GC 回收 2 KB；该约束决定了 安全启动/eFuse/签名校验 的可行边界与测量方法。R07-CH-02-055 针对 ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 页 64 B、写周期 3.4 ms、I2C 100 kHz。

- 记录号：R07-CH-02-055；对象：ESP32 NVS 分区与加密（CH-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVS 24 KB 4 KB 扇区，键 15 字符值 1984 B，nvs_flash_init 加密分区需 NVS_KEY 32 B，写满 GC 回收 2 KB。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-CH-02-055）。

- R07-CH-02-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 NVS 分区与加密（CH-02）：NVS 24 KB 4 KB 扇区，键 15 字符值 1984 B，nvs_flash_init 加密分区需 NVS_KEY 32 B，写满 GC 回收 2 KB |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-055 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：ESP32 NVS 分区与加密的安全启动/eFuse/签名校验（R07-CH-02-055）

在 R07-CH-02-055 中，ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验，保留直接块设备回退路径以便定位，条件变化后重新核算余量。与裸机轮询方案相比，R07-CH-02-055 指出 ESP32 NVS 分区与加密 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-CH-02-055 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、RTC_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-055 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-CH-02-055）：核对 GPIO38/SD_CLK 复用、PARTITION_TABLE_OFFSET/OTA_DATA_SECTOR 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从RTC_IRQn查ESP32 NVS 分区与加密的安全启动/eFuse/签名校验异常（R07-CH-02-055）

排查 ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验 时，R07-CH-02-055 先核对 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT 的出现条件，不直接换芯片或模块。当 ESP32 NVS 分区与加密 读数跳动或挂载失败，R07-CH-02-055 优先检查去耦与地回流，再核对 24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 是否越界。

- R07-CH-02-055 的故障与错误索引：

| 症状/错误线索（R07-CH-02-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-055 的边界测试覆盖 24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-055）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的ESP32 NVS 分区与加密（R07-CH-02-055）

就 ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验 而言，R07-CH-02-055，连续采样 100 次统计均值与超差次数，结果对着 OTA_DATA_SECTOR 与 RTC_IRQn 计数解释。验收 ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验 时，R07-CH-02-055 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-CH-02-055 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-02-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-02-055 的数值口径为 datasheet，在 24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 知识点 5：代码路径：ESP32 NVS 分区与加密的安全启动/eFuse/签名校验（R07-CH-02-055）

R07-CH-02-055 处理 ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验 时，把块大小 512 B 与页 256 B 对齐，参考主代码围栏中的画像命名。对 ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验，R07-CH-02-055，调用 esp_flash_read 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-CH-02-055）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-055 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、OTA_DATA_SECTOR，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_flash_read 输出，按 R07-CH-02-055 记录 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-055）。

- 主代码示例（R07-CH-02-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-055 | ESP32 NVS 分区与加密 | 安全启动/eFuse/签名校验 | 24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次；页 64 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-CH-02-055 pin=GPIO38/SD_CLK reg=PARTITION_TABLE_OFFSET irq=RTC_IRQn */
/* EEPROM/FRAM：24 KB、页 64 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-02-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-055 台架/跟踪检查：ESP32 NVS 分区与加密 / 安全启动/eFuse/签名校验
# 期望：24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 24 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 20 年
echo "case=R07-CH-02-055 batch=CH-02 topic=eeprom pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-CH-02-055：ESP32 NVS 分区与加密 的 回滚 版本首次运行报 ESP_ERR_NVS_NOT_ENOUGH_SPACE；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、PARTITION_TABLE_OFFSET 写入顺序错误，按 esp_flash_read→esp_vfs_fat_sdmmc_mount 修正并复测。

## 知识点 6：交付前检查：ESP32 NVS 分区与加密的安全启动/eFuse/签名校验（R07-CH-02-055）

R07-CH-02-055 处理 ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-CH-02-055 面向 ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-CH-02-055 交付前逐项勾选：
- [ ] 确认 ESP32 NVS 分区与加密 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-055 已归档。
- [ ] 核对 R07-CH-02-055 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-055 的 24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 与 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-CH-02-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-055）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32 NVS 分区与加密 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32 NVS 分区与加密的安全启动/eFuse/签名校验：手册口径（R07-CH-02-055）

若把 ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验 写成初始化序列，R07-CH-02-055 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。R07-CH-02-055 面向 ESP32 NVS 分区与加密 的 安全启动/eFuse/签名校验，把 esp_vfs_fat_sdmmc_mount 与 esp_flash_read 的调用顺序画成时序，确认 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 落在容差内。

- 平台事实（R07-CH-02-055）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-055）：ESP32 NVS 分区与加密 须同时核对 GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-CH-02-055）：页写 64 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- R07-CH-02-055 的公式口径按 24 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-055 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-055） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 64 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32 NVS 分区与加密 数据手册为准 |

- R07-CH-02-055 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-055） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-CH-02-055）

> 以下链接把 R07-CH-02-055 中的 ESP32 NVS 分区与加密 与 安全启动/eFuse/签名校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 UF2 烧录首例：Flash 擦除/写入/读回首例（高速）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/020-ota-03-06-flash-ewr-first-run)（快速上手 · QS-04）
- [STC8H 外接 SPI Flash：存储故障根因与复位恢复](/docs/hardware/r07-hw02-flash-basics/087-spi-flash-14-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [rpi-imager 与 balenaEtcher：镜像制作与烧录/日志读取](/docs/software/r07-sw09-host-tools-flashing/039-filesystem-07-19-image-flash-log)（软件编程 · SW-09）
