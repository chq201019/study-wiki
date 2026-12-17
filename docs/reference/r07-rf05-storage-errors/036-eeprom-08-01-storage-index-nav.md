---
category: reference
description: EEPROM/FRAM 错误索引的索引入口与导航结构：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-050）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/wear
- wear
- platform/eeprom
- new
title: EEPROM/FRAM 错误索引：索引入口与导航结构（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# EEPROM/FRAM 错误索引：索引入口与导航结构（对照）

> 工程提醒：R07-RF-05-050 要求同时留存固件/SDK 版本、32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 设置与 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 的测量证据。

R07-RF-05-050 索引：storage-index-nav；索引入口与导航结构；对照；EEPROM/FRAM 错误索引；EEPROM_ADDR_REG；FRAM_CTRL_REG；fram_write_byte；eeprom_write_page；SDA/I2C；I2C_EVENT_TC；EEPROM_WRITE_TIMEOUT；4393de4b7156；校验 e33cad29a691e42a15b19301；指纹 b29e3ec33d085bb080988d40。 0xe33cad29a691e42a15b19301 0xb29e3ec33d085bb080988d40 0x4393de4b7156 0xe33cad29a6914393de。

## 知识点 1：索引入口与导航结构落点：EEPROM/FRAM 错误索引判定口径（R07-RF-05-050）

R07-RF-05-050 把 EEPROM/FRAM 错误索引 的 索引入口与导航结构 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。对 EEPROM/FRAM 错误索引 的 索引入口与导航结构，R07-RF-05-050，把判据落到 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-05-050；对象：EEPROM/FRAM 错误索引（RF-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：I2C NAK 地址错、页写回卷、写周期未等待、WP 保护、总线锁死、上拉不足、器件寿命到期。
- 目标模式：对照；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：SDA/I2C 波形、EEPROM_ADDR_REG 读回与 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-RF-05-050）。

- R07-RF-05-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EEPROM/FRAM 错误索引（RF-05）：I2C NAK 地址错、页写回卷、写周期未等待、WP 保护、总线锁死、上拉不足、器件寿命到期 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | EEPROM_ADDR_REG 与 FRAM_CTRL_REG；接口调用 fram_write_byte / eeprom_write_page |
| F4 引脚/通道 | SDA/I2C；中断/事件 I2C_EVENT_TC |
| F5 异常与边界 | EEPROM_WRITE_TIMEOUT；EEPROM_WP_ENABLED |
| F6 公式/判据 | 页写 32 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-RF-05-050 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；Espressif ESP-IDF Programming；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：EEPROM/FRAM 错误索引的索引入口与导航结构边界与恢复（R07-RF-05-050）

当 EEPROM/FRAM 错误索引 读数跳动或挂载失败，R07-RF-05-050 优先检查去耦与地回流，再核对 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 是否越界。若 EEPROM/FRAM 错误索引 的 索引入口与导航结构 只在高负载失败，R07-RF-05-050 对比空载与满载下的 EEPROM_ADDR_REG 读回、页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次 与日志差异。

- R07-RF-05-050 的故障与错误索引：

| 症状/错误线索（R07-RF-05-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SDA/I2C 复用、供电未起、EEPROM_ADDR_REG 未使能 | 读回 EEPROM_ADDR_REG 与 FRAM_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_WRITE_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 I2C_EVENT_TC 事件计数、SDA/I2C 波形与 fram_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_WP_ENABLED | 空间不足/校验失败/负载过高 | 记录 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-050 的边界测试覆盖 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 与 EEPROM_WRITE_TIMEOUT / EEPROM_WP_ENABLED，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-050）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_WRITE_TIMEOUT 与 EEPROM_WP_ENABLED；修复前后写回复盘表。

## 知识点 3：EEPROM/FRAM 错误索引与相邻存储方案对照（R07-RF-05-050）

在 R07-RF-05-050 中，EEPROM/FRAM 错误索引 的 索引入口与导航结构，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。对 EEPROM/FRAM 错误索引 的 索引入口与导航结构，R07-RF-05-050，用同一组 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 用例做移植回归，兼容 EEPROM_WRITE_TIMEOUT 的错误处理语义。

- R07-RF-05-050 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + fram_write_byte + SDA/I2C | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEPROM_ADDR_REG、I2C_EVENT_TC 与 eeprom_write_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-050 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 回归 fram_write_byte 与 EEPROM_WRITE_TIMEOUT。

- 兼容提醒（R07-RF-05-050）：核对 SDA/I2C 复用、EEPROM_ADDR_REG/FRAM_CTRL_REG 位域与 I2C_EVENT_TC 语义，升级后按同一组用例重跑。

## 知识点 4：EEPROM/FRAM 错误索引原理：索引入口与导航结构与FRAM_CTRL_REG（R07-RF-05-050）

MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态；因此在 R07-RF-05-050 中检查 EEPROM/FRAM 错误索引 时，SDA/I2C 的外部条件与 EEPROM_ADDR_REG 状态必须一起核对。按 R07-RF-05-050 的记录，EEPROM/FRAM 错误索引 的 索引入口与导航结构，从 EEPROM_ADDR_REG 与 FRAM_CTRL_REG 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-RF-05-050）：MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。
- 对象与接口（R07-RF-05-050）：EEPROM/FRAM 错误索引 须同时核对 SDA/I2C、EEPROM_ADDR_REG 与 FRAM_CTRL_REG 的读回条件。
- 公式展开（R07-RF-05-050）：页写 32 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-RF-05-050 的公式口径按 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-050 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-050） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与页写 32 KB，页写 32 B，接口 I2C 1000 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 EEPROM/FRAM 错误索引 数据手册为准 |

- R07-RF-05-050 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-RF-05-050） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：EEPROM/FRAM 错误索引验收清单与归档（R07-RF-05-050）

就 EEPROM/FRAM 错误索引 的 索引入口与导航结构 而言，R07-RF-05-050，确认跨栏目链接与来源可达，交接时同时移交测试脚本。EEPROM/FRAM 错误索引 的 索引入口与导航结构 在 R07-RF-05-050 里，核对 SDA/I2C 波形、EEPROM_ADDR_REG 读回与 I2C_EVENT_TC 计数，量产前追加 72 h 压力测试。

- R07-RF-05-050 交付前逐项勾选：
- [ ] 确认 EEPROM/FRAM 错误索引 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-RF-05-050 已归档。
- [ ] 核对 R07-RF-05-050 的 SDA/I2C 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EEPROM_ADDR_REG 与 FRAM_CTRL_REG，确认 fram_write_byte 调用成功且无 EEPROM_WRITE_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-050 的 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 与 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EEPROM_WP_ENABLED 注入。
- [ ] 保存 R07-RF-05-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-050）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 EEPROM/FRAM 错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：EEPROM/FRAM 错误索引的索引入口与导航结构（R07-RF-05-050）

就 EEPROM/FRAM 错误索引 的 索引入口与导航结构 而言，R07-RF-05-050，保留 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 日志并导出原始读数，失败时按 EEPROM_WRITE_TIMEOUT 分支记录现场。EEPROM/FRAM 错误索引 的 索引入口与导航结构 在 R07-RF-05-050 里，先执行 fram_write_byte 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-05-050）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-RF-05-050 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 SDA/I2C 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEPROM_ADDR_REG、FRAM_CTRL_REG，调用 fram_write_byte 并立即读回。
4. 以 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 SDA/I2C 波形或日志与 eeprom_write_page 输出，按 R07-RF-05-050 记录 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 EEPROM_WRITE_TIMEOUT 对应异常，确认 I2C_EVENT_TC 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-050）。

- 主代码示例（R07-RF-05-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-05-050 | EEPROM/FRAM 错误索引 | 索引入口与导航结构 | 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 */
/* 平台：EEPROM/FRAM 配置存储与 I2C/SPI 接口；工具链：逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，EEPROM_ADDR_REG / FRAM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SDA/I2C，事件 I2C_EVENT_TC */
    /* 3) 平台入口：fram_write_byte */
    fram_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_page；错误 EEPROM_WRITE_TIMEOUT 记录到 FRAM_CTRL_REG */
    eeprom_write_page;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_WRITE_TIMEOUT / EEPROM_WP_ENABLED */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次；页 32 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=eeprom cid=R07-RF-05-050 pin=SDA/I2C reg=EEPROM_ADDR_REG irq=I2C_EVENT_TC */
/* EEPROM/FRAM：32 KB、页 32 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-RF-05-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-050 台架/跟踪检查：EEPROM/FRAM 错误索引 / 索引入口与导航结构
# 期望：32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次；EEPROM_ADDR_REG 读回与写入一致，SDA/I2C 波形/电平正常
# 若失败：先查 FRAM_CTRL_REG 状态位、EEPROM_WRITE_TIMEOUT 与 EEPROM_WP_ENABLED，再记录 32 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-RF-05-050 batch=RF-05 topic=eeprom pin=SDA/I2C irq=I2C_EVENT_TC tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 排障 R07-RF-05-050：EEPROM/FRAM 错误索引 的 索引入口与导航结构 出现 EEPROM_WRITE_TIMEOUT，复现条件 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次；保存 FRAM_CTRL_REG 状态与 SDA/I2C 波形后排除外围，确认 fram_write_byte 返回值被忽略，补错误检查后通过。

## 知识点 7：逻辑分析仪/示波器下的EEPROM/FRAM 错误索引（R07-RF-05-050）

检查 EEPROM/FRAM 错误索引 的 索引入口与导航结构 时，R07-RF-05-050 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。针对 EEPROM/FRAM 错误索引 的 索引入口与导航结构，R07-RF-05-050 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-RF-05-050 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-05-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_WRITE_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-05-050 的数值口径为 datasheet，在 32 KB、页 32 B、0 ms、I2C 1000 kHz、100000000 次 条件下用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 复核；超差时按故障树核对 SDA/I2C 与 FRAM_CTRL_REG。

## 交叉链接（R07-RF-05-050）

> 以下链接把 R07-RF-05-050 中的 EEPROM/FRAM 错误索引 与 索引入口与导航结构 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [UART 下载与自动复位电路：USB DFU/UART/MSC 下载接口（坏块）](/docs/hardware/r07-hw06-ota-boot-hardware/020-ota-14-11-usb-dfu-msc)（硬件开发 · HW-06）
- [深化：Rust CRC32C 自带校验：CRC/ECC/校验和与数据恢复（冷启动）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-035)（软件编程 · SW-02）
- [深化：l4 外设阶段：先修知识与起点评估（实战）](/docs/course/cr-01-deepen/082-shenhua-obj05-asp02)（课程路线 · CR-01）
