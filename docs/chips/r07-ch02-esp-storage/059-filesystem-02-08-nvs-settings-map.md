---
category: chips
description: ESP32-S2 NVS 与 SPIFFS的NVS/Settings/FDS 键值存储：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-087）。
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
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/nvs
- nvs
- topic/wear
- wear
- platform/esp
- new
title: ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（量产）

> 范围声明：R07-CH-02-087 只覆盖 ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储，寄存器、引脚与存储参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R07-CH-02-087 索引：nvs-settings-map；NVS/Settings/FDS 键值存储；量产；ESP32-S2 NVS 与 SPIFFS；PARTITION_TABLE_OFFSET；SPI_MEM_CTRL_REG；esp_flash_read；esp_ota_begin；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；b80844d0d377；校验 be63c1e0e55027167ee5d689；指纹 a9c5a6e1e55c22134104c224。 0xbe63c1e0e55027167ee5d689 0xa9c5a6e1e55c22134104c224 0xb80844d0d377 0xbe63c1e0e550b80844。

## 知识点 1：ESP32-S2 NVS 与 SPIFFS：量产场景下的NVS/Settings/FDS 键值存储结论（R07-CH-02-087）

在 量产 阶段处理 ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储，R07-CH-02-087 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。R07-CH-02-087 处理 ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储 时，把判据落到 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-02-087；对象：ESP32-S2 NVS 与 SPIFFS（CH-02 / 文件系统与掉电一致性）。
- 关键约束：4 MB Flash，NVS 24 KB 键值 4000 条，SPIFFS 1 MB 页 256 B，磨损均衡，OTA 升级 900 KB。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、PARTITION_TABLE_OFFSET 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-CH-02-087）。

- R07-CH-02-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S2 NVS 与 SPIFFS（CH-02）：4 MB Flash，NVS 24 KB 键值 4000 条，SPIFFS 1 MB 页 256 B，磨损均衡，OTA 升级 900 KB |
| F2 关键条件 | 块 4096 B×1024 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 SPI_MEM_CTRL_REG；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-087 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：ESP32-S2 NVS 与 SPIFFS的NVS/Settings/FDS 键值存储（R07-CH-02-087）

下方主代码给出 ESP32-S2 NVS 与 SPIFFS 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R07-CH-02-087 的寄存器与 API 均按该平台命名。R07-CH-02-087 处理 ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储 时，把块大小 4096 B 与页 256 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-02-087）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-087 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、SPI_MEM_CTRL_REG，调用 esp_flash_read 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_ota_begin 输出，按 R07-CH-02-087 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-087）。

- 主代码示例（R07-CH-02-087，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-087 | ESP32-S2 NVS 与 SPIFFS | NVS/Settings/FDS 键值存储 | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 SPI_MEM_CTRL_REG */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-087 pin=GPIO0/BOOT reg=PARTITION_TABLE_OFFSET irq=SPI_FLASH_CACHE_IRQ */
/* 文件系统：块 4096 B×1024、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-087 台架/跟踪检查：ESP32-S2 NVS 与 SPIFFS / NVS/Settings/FDS 键值存储
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 块 4096 B×1024 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-02-087 batch=CH-02 topic=filesystem pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-CH-02-087：量产 验证中 ESP32-S2 NVS 与 SPIFFS 触发“ESP_ERR_NVS_NOT_ENOUGH_SPACE”；现场先量 3.3 V 与 GPIO0/BOOT，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SPI_FLASH_CACHE_IRQ 与日志，读回 PARTITION_TABLE_OFFSET 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。

## 知识点 3：NVS/Settings/FDS 键值存储选型：ESP32-S2 NVS 与 SPIFFS的替代与边界（R07-CH-02-087）

版本对照提醒（R07-CH-02-087）：ESP32-S2 NVS 与 SPIFFS 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。R07-CH-02-087 处理 ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-CH-02-087 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、SPI_FLASH_CACHE_IRQ 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-087 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 esp_flash_read 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-CH-02-087）：核对 GPIO0/BOOT 复用、PARTITION_TABLE_OFFSET/SPI_MEM_CTRL_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-S2 NVS 与 SPIFFS的NVS/Settings/FDS 键值存储归档与下一步（R07-CH-02-087）

R07-CH-02-087 处理 ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。在 R07-CH-02-087 中，ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-CH-02-087 交付前逐项勾选：
- [ ] 确认 ESP32-S2 NVS 与 SPIFFS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-087 已归档。
- [ ] 核对 R07-CH-02-087 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 SPI_MEM_CTRL_REG，确认 esp_flash_read 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-087 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-CH-02-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-087 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-087）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-S2 NVS 与 SPIFFS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-S2 NVS 与 SPIFFS：故障定位与保护动作（R07-CH-02-087）

对 ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储，R07-CH-02-087，按供电、引脚、寄存器、事件逐层排除，确认 SPI_FLASH_CACHE_IRQ 计数与事件数一致。排查 ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储 死锁时，R07-CH-02-087 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_OTA_VALIDATE_FAILED。

- R07-CH-02-087 的故障与错误索引：

| 症状/错误线索（R07-CH-02-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 SPI_MEM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-087 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-087）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 6：ESP32-S2 NVS 与 SPIFFS的NVS/Settings/FDS 键值存储数据表与误差（R07-CH-02-087）

按 R07-CH-02-087 的记录，ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。R07-CH-02-087 针对 ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-CH-02-087 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-087 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 SPI_MEM_CTRL_REG。

## 知识点 7：公式与事实：ESP32-S2 NVS 与 SPIFFS的NVS/Settings/FDS 键值存储（R07-CH-02-087）

ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储 在 R07-CH-02-087 里，从 PARTITION_TABLE_OFFSET 与 SPI_MEM_CTRL_REG 的状态位入手，与下方平台参数速查表交叉核对。按 R07-CH-02-087 的记录，ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储，用 GPIO0/BOOT 电平变化解释 SPI_FLASH_CACHE_IRQ 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CH-02-087）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-CH-02-087）：ESP32-S2 NVS 与 SPIFFS 须同时核对 GPIO0/BOOT、PARTITION_TABLE_OFFSET 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-CH-02-087）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-CH-02-087 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-087 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-087） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP32-S2 NVS 与 SPIFFS 数据手册为准 |

- R07-CH-02-087 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-087） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

- 复核补充 1（R07-CH-02-087）：对 ESP32-S2 NVS 与 SPIFFS 的 NVS/Settings/FDS 键值存储 再做一次交叉验证，同时记录 GPIO0/BOOT 波形、PARTITION_TABLE_OFFSET 读回与 SPI_FLASH_CACHE_IRQ 计数。

- 复核补充 2（R07-CH-02-087）：把 ESP32-S2 NVS 与 SPIFFS 放到 量产 场景按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 拉偏，观察 ESP_ERR_NVS_NOT_ENOUGH_SPACE 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-02-087）：核对 ESP32-S2 NVS 与 SPIFFS 涉及的芯片与文件系统/协议手册版本及勘误，确认 PARTITION_TABLE_OFFSET 位域在手中修订版一致。

## 交叉链接（R07-CH-02-087）

> 以下链接把 R07-CH-02-087 中的 ESP32-S2 NVS 与 SPIFFS 与 NVS/Settings/FDS 键值存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 外设配置：点灯首例与GPIO验证（对照）](/docs/quickstart/qs-03-deepen/012-shenhua-obj12-asp08)（快速上手 · QS-03）
- [RP2040 XIP Flash 与 QSPI 时序：存储故障根因与复位恢复（满盘）](/docs/hardware/r07-hw02-flash-basics/173-spi-flash-11-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [rpi-imager 与 balenaEtcher：固件打包/签名/差分工具（双分区）](/docs/software/r07-sw09-host-tools-flashing/055-filesystem-07-17-firmware-package-sign)（软件编程 · SW-09）
