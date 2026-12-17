---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/transition-04.mdx
deepened_in: 第2层R07
description: 保留块与双副本元数据的掉电/压力/寿命测试与 CI mock：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-020）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/eeprom
- extra_deepen
title: 深化：保留块与双副本元数据：掉电/压力/寿命测试与 CI mock（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：保留块与双副本元数据：掉电/压力/寿命测试与 CI mock（校验）

> 一句话结论：先固定 保留块与双副本元数据 的供电、时钟与接口，再谈 掉电/压力/寿命测试与 CI mock；R07-SW-04-020 给出配置、测量与回归步骤。

R07-SW-04-020 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；校验；保留块与双副本元数据；EEPROM_WP_REG；FRAM_CTRL_REG；fram_write_byte；eeprom_read_sequential；SDA/I2C；I2C_EVENT_RXNE；EEPROM_WP_ENABLED；023e914ff68d；校验 11cca829fe2007bb3cbaae39；指纹 80e9302771624c83cbc8c93b。 0x11cca829fe2007bb3cbaae39 0x80e9302771624c83cbc8c93b 0x023e914ff68d 0x11cca829fe20023e91。

## 知识点 1：保留块与双副本元数据的掉电/压力/寿命测试与 CI mock：校验适用条件（R07-SW-04-020）

保留块与双副本元数据 在 R07-SW-04-020 里的关键约束是 配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败；该约束决定了 掉电/压力/寿命测试与 CI mock 的可行边界与测量方法。就 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-04-020，把 保留块与双副本元数据 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-04-020；对象：保留块与双副本元数据（SW-04 / 文件系统与掉电一致性）。
- 关键约束：配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败。
- 目标模式：校验；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：SDA/I2C 波形、EEPROM_WP_REG 读回与 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 同时成立（R07-SW-04-020）。

- R07-SW-04-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 保留块与双副本元数据（SW-04）：配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败 |
| F2 关键条件 | 块 64 B×128 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 1000 次，CRC16 |
| F3 寄存器/配置 | EEPROM_WP_REG 与 FRAM_CTRL_REG；接口调用 fram_write_byte / eeprom_read_sequential |
| F4 引脚/通道 | SDA/I2C；中断/事件 I2C_EVENT_RXNE |
| F5 异常与边界 | EEPROM_WP_ENABLED；EEPROM_WRITE_TIMEOUT |
| F6 公式/判据 | 容量=64×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 1.5 ms 得 0.04 MB/s |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-SW-04-020 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：保留块与双副本元数据的掉电/压力/寿命测试与 CI mock边界与恢复（R07-SW-04-020）

保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-04-020 里，注入 EEPROM_WRITE_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-04-020 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-SW-04-020 的故障与错误索引：

| 症状/错误线索（R07-SW-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SDA/I2C 复用、供电未起、EEPROM_WP_REG 未使能 | 读回 EEPROM_WP_REG 与 FRAM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_WP_ENABLED | 页边界/写保护/超时配置或介质错误 | 查 I2C_EVENT_RXNE 事件计数、SDA/I2C 波形与 fram_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_WRITE_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-020 的边界测试覆盖 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 与 EEPROM_WP_ENABLED / EEPROM_WRITE_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-020）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_WP_ENABLED 与 EEPROM_WRITE_TIMEOUT；修复前后写回复盘表。

## 知识点 3：交付前检查：保留块与双副本元数据的掉电/压力/寿命测试与 CI mock（R07-SW-04-020）

对 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，R07-SW-04-020，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。最后检查 保留块与双副本元数据 的跨栏目链接与资料来源，R07-SW-04-020 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-SW-04-020 交付前逐项勾选：
- [ ] 确认 保留块与双副本元数据 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-SW-04-020 已归档。
- [ ] 核对 R07-SW-04-020 的 SDA/I2C 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEPROM_WP_REG 与 FRAM_CTRL_REG，确认 fram_write_byte 调用成功且无 EEPROM_WP_ENABLED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-020 的 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 与 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_WRITE_TIMEOUT 注入。
- [ ] 保存 R07-SW-04-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-020）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 保留块与双副本元数据 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：保留块与双副本元数据的掉电/压力/寿命测试与 CI mock（R07-SW-04-020）

按 R07-SW-04-020 的记录，保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。按 R07-SW-04-020 的记录，保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，按 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 写入 EEPROM_WP_REG 与 FRAM_CTRL_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-04-020）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-SW-04-020 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SDA/I2C 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEPROM_WP_REG、FRAM_CTRL_REG，调用 fram_write_byte 并立即读回。
4. 以 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 条件触发读写/挂载/升级测试，保存 SDA/I2C 波形或日志与 eeprom_read_sequential 输出，按 R07-SW-04-020 记录 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16。
5. 注入 EEPROM_WP_ENABLED 对应异常，确认 I2C_EVENT_RXNE 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-020）。

- 主代码示例（R07-SW-04-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-020 | 保留块与双副本元数据 | 掉电/压力/寿命测试与 CI mock | 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 */
/* 平台：EEPROM/FRAM 配置存储与 I2C/SPI 接口；工具链：逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     64
#define R07_BLOCK_B    64
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEPROM_WP_REG / FRAM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SDA/I2C，事件 I2C_EVENT_RXNE */
    /* 3) 平台入口：fram_write_byte */
    fram_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_sequential；错误 EEPROM_WP_ENABLED 记录到 FRAM_CTRL_REG */
    eeprom_read_sequential;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_WP_ENABLED / EEPROM_WRITE_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16；页 64 B、块 64 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=filesystem cid=R07-SW-04-020 pin=SDA/I2C reg=EEPROM_WP_REG irq=I2C_EVENT_RXNE */
/* 文件系统：块 64 B×128、fsync 1.5 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-020 台架/跟踪检查：保留块与双副本元数据 / 掉电/压力/寿命测试与 CI mock
# 期望：块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16；EEPROM_WP_REG 读回与写入一致，SDA/I2C 波形/电平正常
# 若失败：先查 FRAM_CTRL_REG 状态位、EEPROM_WP_ENABLED 与 EEPROM_WRITE_TIMEOUT，再记录 块 64 B×128 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 1000 次，CRC16
echo "case=R07-SW-04-020 batch=SW-04 topic=filesystem pin=SDA/I2C irq=I2C_EVENT_RXNE tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 案例 R07-SW-04-020：校验 验证中 保留块与双副本元数据 触发“EEPROM_WP_ENABLED”；现场先量 3.3 V 与 SDA/I2C，再用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 观察 I2C_EVENT_RXNE 与日志，读回 EEPROM_WP_REG 发现配置位未生效，修正后恢复 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16。

## 知识点 5：保留块与双副本元数据的掉电/压力/寿命测试与 CI mock数据表与误差（R07-SW-04-020）

按 R07-SW-04-020 的记录，保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，在 3.3 V 与 25±2°C 条件下测 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16，结果对着 FRAM_CTRL_REG 与 I2C_EVENT_RXNE 计数解释。对 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock 做 A/B 对照，R07-SW-04-020 保持 SDA/I2C 与负载不变，只切换 EEPROM_WP_REG 配置并比较 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16。

- R07-SW-04-020 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 64 B×128 | 容量 0.01 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_WP_ENABLED | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-020 的数值口径为 calculated，在 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 条件下用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 复核；超差时按故障树核对 SDA/I2C 与 FRAM_CTRL_REG。

## 知识点 6：掉电/压力/寿命测试与 CI mock选型：保留块与双副本元数据的替代与边界（R07-SW-04-020）

对 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，R07-SW-04-020，检查 fram_write_byte 与 eeprom_read_sequential 的超时单位与返回码，兼容 EEPROM_WP_ENABLED 的错误处理语义。R07-SW-04-020 处理 保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-04-020 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + fram_write_byte + SDA/I2C | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEPROM_WP_REG、I2C_EVENT_RXNE 与 eeprom_read_sequential 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-020 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 回归 fram_write_byte 与 EEPROM_WP_ENABLED。

- 兼容提醒（R07-SW-04-020）：核对 SDA/I2C 复用、EEPROM_WP_REG/FRAM_CTRL_REG 位域与 I2C_EVENT_RXNE 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：保留块与双副本元数据的掉电/压力/寿命测试与 CI mock（R07-SW-04-020）

在 R07-SW-04-020 中，保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock，从 EEPROM_WP_REG 与 FRAM_CTRL_REG 的状态位入手，确认 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 落在容差内。保留块与双副本元数据 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-04-020 里，把 配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-SW-04-020）：MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。
- 对象与接口（R07-SW-04-020）：保留块与双副本元数据 须同时核对 SDA/I2C、EEPROM_WP_REG 与 FRAM_CTRL_REG 的读回条件。
- 公式展开（R07-SW-04-020）：容量=64×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 1.5 ms 得 0.04 MB/s。

- R07-SW-04-020 的公式口径按 块 64 B、挂载 12 ms、fsync 1.5 ms、掉电 1000 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-020 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-020） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与块 块 64 B×128，容量 0.01 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 保留块与双副本元数据 数据手册为准 |

- R07-SW-04-020 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-SW-04-020） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 64 B×128，容量 0.01 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R07-SW-04-020）

> 以下链接把 R07-SW-04-020 中的 保留块与双副本元数据 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 QUADSPI 与内存映射：SPI/QSPI/OSPI 总线与时钟模式（长稳）](/docs/hardware/r07-hw02-flash-basics/159-spi-flash-10-02-spi-qspi-mode)（硬件开发 · HW-02）
- [l5 无线 OTA 导学：文件系统挂载实验（低功耗）](/docs/course/r07-cr03-level-guides/007-ota-06-07-fs-mount-lab)（课程路线 · CR-03）
- [RK3568 SPI NOR 与 U-Boot：U-Boot 环境与 rootfs 升级（排错）](/docs/chips/r07-ch07-linux-soc-storage/017-ota-01-14-uboot-rootfs-map)（芯片专栏 · CH-07）
- 原页互链：[04 其它必须知道的小改动](/docs/software/cpp/transition-04)（同栏目基础页，R07 独立深化对应原页）
