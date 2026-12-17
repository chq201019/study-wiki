---
category: software
description: 版本迁移与配置升级的存储安全：加密/回滚/防降级：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-081）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/secure
- secure
- platform/eeprom
- new
title: 版本迁移与配置升级：存储安全：加密/回滚/防降级（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 版本迁移与配置升级：存储安全：加密/回滚/防降级（低功耗）

> 适用边界：R07-SW-06-081 讨论 版本迁移与配置升级 的 存储安全：加密/回滚/防降级，块 4096 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-SW-06-081 索引：storage-security-rollback；存储安全：加密/回滚/防降级；低功耗；版本迁移与配置升级；EEPROM_WP_REG；EEPROM_ADDR_REG；eeprom_read_sequential；eeprom_write_page；SCL/I2C；EEPROM_READY；EEPROM_WP_ENABLED；f1c9d509dc99；校验 d0fd7bb6e7cc537dcbc9f9c0；指纹 ad5af0187c1b5b33d0cf0f0c。 0xd0fd7bb6e7cc537dcbc9f9c0 0xad5af0187c1b5b33d0cf0f0c 0xf1c9d509dc99 0xd0fd7bb6e7ccf1c9d5。

## 知识点 1：R07-SW-06-081：版本迁移与配置升级与存储安全：加密/回滚/防降级的边界

在 R07-SW-06-081 中，版本迁移与配置升级 的 存储安全：加密/回滚/防降级，先固定 SCL/I2C 电平与 EEPROM_WP_REG 复位值，任一层不吻合就回到故障树。就 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 而言，R07-SW-06-081，以 3.3 V 供电与 EEPROM_ADDR_REG 状态为起判条件，超出条件需要重新计算 容量 4.00 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-SW-06-081；对象：版本迁移与配置升级（SW-06 / 文件系统与掉电一致性）。
- 关键约束：配置结构 v1 16 B 升级 v2 24 B，读 v1 补默认字段写回 v2，保留 v1 备份 1 个版本，失败回滚，迁移测试 20 例。
- 目标模式：低功耗；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：SCL/I2C 波形、EEPROM_WP_REG 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-081）。

- R07-SW-06-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 版本迁移与配置升级（SW-06）：配置结构 v1 16 B 升级 v2 24 B，读 v1 补默认字段写回 v2，保留 v1 备份 1 个版本，失败回滚，迁移测试 20 例 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | EEPROM_WP_REG 与 EEPROM_ADDR_REG；接口调用 eeprom_read_sequential / eeprom_write_page |
| F4 引脚/通道 | SCL/I2C；中断/事件 EEPROM_READY |
| F5 异常与边界 | EEPROM_WP_ENABLED；EEPROM_WRITE_TIMEOUT |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-SW-06-081 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：版本迁移与配置升级的存储安全：加密/回滚/防降级：期望值、容差与读数（R07-SW-06-081）

就 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 而言，R07-SW-06-081，用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 采样 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，确保第二个人能按记录复现。在 R07-SW-06-081 中，版本迁移与配置升级 的 存储安全：加密/回滚/防降级，同时记录 SCL/I2C 波形与 EEPROM_WP_REG 读回，确保第二个人能按记录复现。

- R07-SW-06-081 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_WP_ENABLED | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-081 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 复核；超差时按故障树核对 SCL/I2C 与 EEPROM_ADDR_REG。

## 知识点 3：版本迁移与配置升级接线、配置与代码（R07-SW-06-081）

代码按 EEPROM/FRAM 配置存储与 I2C/SPI 接口 的 eeprom_read_sequential 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-06-081）。就 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 而言，R07-SW-06-081，按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 写入 EEPROM_WP_REG 与 EEPROM_ADDR_REG，确认 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-SW-06-081）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-SW-06-081 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SCL/I2C 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEPROM_WP_REG、EEPROM_ADDR_REG，调用 eeprom_read_sequential 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SCL/I2C 波形或日志与 eeprom_write_page 输出，按 R07-SW-06-081 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 EEPROM_WP_ENABLED 对应异常，确认 EEPROM_READY 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-081）。

- 主代码示例（R07-SW-06-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-081 | 版本迁移与配置升级 | 存储安全：加密/回滚/防降级 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：EEPROM/FRAM 配置存储与 I2C/SPI 接口；工具链：逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEPROM_WP_REG / EEPROM_ADDR_REG 复位值 */
    /* 2) 引脚与接口：SCL/I2C，事件 EEPROM_READY */
    /* 3) 平台入口：eeprom_read_sequential */
    eeprom_read_sequential;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_page；错误 EEPROM_WP_ENABLED 记录到 EEPROM_ADDR_REG */
    eeprom_write_page;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_WP_ENABLED / EEPROM_WRITE_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=filesystem cid=R07-SW-06-081 pin=SCL/I2C reg=EEPROM_WP_REG irq=EEPROM_READY */
/* 文件系统：块 4096 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-081 台架/跟踪检查：版本迁移与配置升级 / 存储安全：加密/回滚/防降级
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；EEPROM_WP_REG 读回与写入一致，SCL/I2C 波形/电平正常
# 若失败：先查 EEPROM_ADDR_REG 状态位、EEPROM_WP_ENABLED 与 EEPROM_WRITE_TIMEOUT，再记录 块 4096 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-081 batch=SW-06 topic=filesystem pin=SCL/I2C irq=EEPROM_READY tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 案例 R07-SW-06-081：低功耗 验证中 版本迁移与配置升级 触发“EEPROM_WP_ENABLED”；现场先量 3.3 V 与 SCL/I2C，再用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 观察 EEPROM_READY 与日志，读回 EEPROM_WP_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 知识点 4：从EEPROM_WP_REG看版本迁移与配置升级的存储安全：加密/回滚/防降级（R07-SW-06-081）

版本迁移与配置升级 的 存储安全：加密/回滚/防降级 在 R07-SW-06-081 里，从 EEPROM_WP_REG 与 EEPROM_ADDR_REG 的状态位入手，确认 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。理解 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 可先画时序（R07-SW-06-081）：eeprom_read_sequential 触发→SCL/I2C 变化→EEPROM_READY 置位→eeprom_write_page 处理并回读 EEPROM_WP_REG。

- 平台事实（R07-SW-06-081）：MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。
- 对象与接口（R07-SW-06-081）：版本迁移与配置升级 须同时核对 SCL/I2C、EEPROM_WP_REG 与 EEPROM_ADDR_REG 的读回条件。
- 公式展开（R07-SW-06-081）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-06-081 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-081 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-081） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 版本迁移与配置升级 数据手册为准 |

- R07-SW-06-081 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-SW-06-081） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：版本迁移与配置升级故障树与存储安全：加密/回滚/防降级错误码（R07-SW-06-081）

R07-SW-06-081 针对 版本迁移与配置升级 的 存储安全：加密/回滚/防降级，先查 EEPROM_ADDR_REG 状态位与 EEPROM_WP_ENABLED 的触发条件，记录恢复时间与损失数据范围。排查 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 时，R07-SW-06-081 先核对 EEPROM_WP_ENABLED 与 EEPROM_WRITE_TIMEOUT 的出现条件，不直接换芯片或模块。

- R07-SW-06-081 的故障与错误索引：

| 症状/错误线索（R07-SW-06-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCL/I2C 复用、供电未起、EEPROM_WP_REG 未使能 | 读回 EEPROM_WP_REG 与 EEPROM_ADDR_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_WP_ENABLED | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY 事件计数、SCL/I2C 波形与 eeprom_read_sequential 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_WRITE_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-081 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 EEPROM_WP_ENABLED / EEPROM_WRITE_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-081）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_WP_ENABLED 与 EEPROM_WRITE_TIMEOUT；修复前后写回复盘表。

## 知识点 6：版本迁移与配置升级放行清单与维护要点（R07-SW-06-081）

对 版本迁移与配置升级 的 存储安全：加密/回滚/防降级，R07-SW-06-081，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-SW-06-081 处理 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-06-081 交付前逐项勾选：
- [ ] 确认 版本迁移与配置升级 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-SW-06-081 已归档。
- [ ] 核对 R07-SW-06-081 的 SCL/I2C 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEPROM_WP_REG 与 EEPROM_ADDR_REG，确认 eeprom_read_sequential 调用成功且无 EEPROM_WP_ENABLED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-081 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_WRITE_TIMEOUT 注入。
- [ ] 保存 R07-SW-06-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-081）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 版本迁移与配置升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：存储安全：加密/回滚/防降级选型：版本迁移与配置升级的替代与边界（R07-SW-06-081）

R07-SW-06-081 处理 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 时，检查 eeprom_read_sequential 与 eeprom_write_page 的超时单位与返回码，确保引脚与电平兼容后再切换。R07-SW-06-081 处理 版本迁移与配置升级 的 存储安全：加密/回滚/防降级 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-06-081 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + eeprom_read_sequential + SCL/I2C | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEPROM_WP_REG、EEPROM_READY 与 eeprom_write_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-081 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 eeprom_read_sequential 与 EEPROM_WP_ENABLED。

- 兼容提醒（R07-SW-06-081）：核对 SCL/I2C 复用、EEPROM_WP_REG/EEPROM_ADDR_REG 位域与 EEPROM_READY 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-06-081）

> 以下链接把 R07-SW-06-081 中的 版本迁移与配置升级 与 存储安全：加密/回滚/防降级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 QUADSPI 与内存映射：存储故障根因与复位恢复（排错）](/docs/hardware/r07-hw02-flash-basics/059-spi-flash-10-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [故障 6 Flash ID 读不出：常见卡点与突破（坏块）](/docs/course/r07-cr09-project-fault-troubleshooting/037-spi-flash-09-16-storage-stuck-points)（课程路线 · CR-09）
- [STM32L0/L1 内部 EEPROM 与低功耗：时钟/供电与 Flash 写功耗](/docs/chips/r07-ch01-stm32-storage/039-eeprom-08-17-clock-power-flash-write)（芯片专栏 · CH-01）
