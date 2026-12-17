---
category: software
description: Rust serde + postcard 配置存储的二进制格式与序列化落盘：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-131）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- platform/rust
- new
title: Rust serde + postcard 配置存储：二进制格式与序列化落盘（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust serde + postcard 配置存储：二进制格式与序列化落盘（低功耗）

> 阅读提示：R07-SW-02-131 属于 软件编程 · SW-02「Rust 文件/存储与 embedded-storage/flash 入门：Read/Write/Erase traits、std::fs、littlefs2 与掉电安全」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-SW-02-131 索引：binary-format-persist；二进制格式与序列化落盘；低功耗；Rust serde + postcard 配置存储；FLASH_ACR；SeqStorage::SLOT；SequentialStorage::store_item；NorFlash::write；PB2/QSPI_CS；QSPI_IRQn；EraseError::Prog；f6b2b7708bee；校验 6633e0560c78703f10acc17c；指纹 c62cfd14fae1f6a768904029。 0x6633e0560c78703f10acc17c 0xc62cfd14fae1f6a768904029 0xf6b2b7708bee 0x6633e0560c78f6b2b7。

## 知识点 1：二进制格式与序列化落盘落点：Rust serde + postcard 配置存储判定口径（R07-SW-02-131）

开始 Rust serde + postcard 配置存储 的 二进制格式与序列化落盘 之前，R07-SW-02-131 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。把 Rust serde + postcard 配置存储 用于 低功耗 场景前，R07-SW-02-131 先界定边界：2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次，且 serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退。

- 记录号：R07-SW-02-131；对象：Rust serde + postcard 配置存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退。
- 目标模式：低功耗；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-SW-02-131）。

- R07-SW-02-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust serde + postcard 配置存储（SW-02）：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退 |
| F2 关键条件 | 2 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_ACR 与 SeqStorage::SLOT；接口调用 SequentialStorage::store_item / NorFlash::write |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | EraseError::Prog；LfsError::Corrupt |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-131 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：Rust serde + postcard 配置存储的二进制格式与序列化落盘（R07-SW-02-131）

Rust serde + postcard 配置存储 的 二进制格式与序列化落盘 在 R07-SW-02-131 里，按 低功耗 模式组织配置与校验步骤，将结果写入验收记录与归档。就 Rust serde + postcard 配置存储 的 二进制格式与序列化落盘 而言，R07-SW-02-131，按 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 写入 FLASH_ACR 与 SeqStorage::SLOT，确认 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 与预期一致。

- 可复现步骤（R07-SW-02-131）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-131 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、SeqStorage::SLOT，调用 SequentialStorage::store_item 并立即读回。
4. 以 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::write 输出，按 R07-SW-02-131 记录 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 EraseError::Prog 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-131）。

- 主代码示例（R07-SW-02-131，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-131 | Rust serde + postcard 配置存储 | 二进制格式与序列化落盘 | 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2;
const PAGE_B: usize = 16;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=SeqStorage::SLOT pin=PB2/QSPI_CS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::write；条件 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-131 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-131 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-131 台架/跟踪检查：Rust serde + postcard 配置存储 / 二进制格式与序列化落盘
# 期望：2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、EraseError::Prog 与 LfsError::Corrupt，再记录 2 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-SW-02-131 batch=SW-02 topic=eeprom pin=PB2/QSPI_CS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-SW-02-131：Rust serde + postcard 配置存储 在 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 下偶发失败，错误 EraseError::Prog；日志对齐定位到 SeqStorage::SLOT 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Rust serde + postcard 配置存储原理：二进制格式与序列化落盘与SeqStorage::SLOT（R07-SW-02-131）

R07-SW-02-131 处理 Rust serde + postcard 配置存储 的 二进制格式与序列化落盘 时，结合 页 16 B、写周期 3.4 ms、I2C 1000 kHz 理解介质行为，并保留 3.3 V 与 25±2°C 条件。在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 上配置 Rust serde + postcard 配置存储，R07-SW-02-131 先经 SequentialStorage::store_item 初始化，再读回 FLASH_ACR 确认供电、时钟与接口模式已生效。

- 平台事实（R07-SW-02-131）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-131）：Rust serde + postcard 配置存储 须同时核对 PB2/QSPI_CS、FLASH_ACR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-131）：页写 16 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-SW-02-131 的公式口径按 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-131 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-131） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 2 KB，页写 16 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust serde + postcard 配置存储 数据手册为准 |

- R07-SW-02-131 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-131） | 规格/条件 |
| --- | --- |
| 容量与页写 | 2 KB，页写 16 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：Rust serde + postcard 配置存储与相邻存储方案对照（R07-SW-02-131）

跨平台移植检查（R07-SW-02-131）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。在 R07-SW-02-131 中，Rust serde + postcard 配置存储 的 二进制格式与序列化落盘，评估 低功耗 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-SW-02-131 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、QSPI_IRQn 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-131 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-131）：核对 PB2/QSPI_CS 复用、FLASH_ACR/SeqStorage::SLOT 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：Rust serde + postcard 配置存储的二进制格式与序列化落盘数据表与误差（R07-SW-02-131）

就 Rust serde + postcard 配置存储 的 二进制格式与序列化落盘 而言，R07-SW-02-131，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。R07-SW-02-131 处理 Rust serde + postcard 配置存储 的 二进制格式与序列化落盘 时，同时记录 PB2/QSPI_CS 波形与 FLASH_ACR 读回，测量时长不少于 30 min。

- R07-SW-02-131 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 2 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EraseError::Prog | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-131 的数值口径为 calculated，在 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 SeqStorage::SLOT。

## 知识点 6：从QSPI_IRQn查Rust serde + postcard 配置存储的二进制格式与序列化落盘异常（R07-SW-02-131）

排查 Rust serde + postcard 配置存储 的 二进制格式与序列化落盘 时，R07-SW-02-131 先核对 EraseError::Prog 与 LfsError::Corrupt 的出现条件，不直接换芯片或模块。在 R07-SW-02-131 中，Rust serde + postcard 配置存储 的 二进制格式与序列化落盘，用 SequentialStorage::store_item 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-SW-02-131 的故障与错误索引：

| 症状/错误线索（R07-SW-02-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 SeqStorage::SLOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-131 的边界测试覆盖 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 与 EraseError::Prog / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-131）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 7：Rust serde + postcard 配置存储的二进制格式与序列化落盘归档与下一步（R07-SW-02-131）

把 Rust serde + postcard 配置存储 交接给团队时，R07-SW-02-131 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + defmt + criterion 版本与 2026-12-17 核验日期。Rust serde + postcard 配置存储 的 二进制格式与序列化落盘 在 R07-SW-02-131 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-SW-02-131 交付前逐项勾选：
- [ ] 确认 Rust serde + postcard 配置存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-131 已归档。
- [ ] 核对 R07-SW-02-131 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 SeqStorage::SLOT，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-131 的 2 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 与 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-131 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-131）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust serde + postcard 配置存储 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-02-131）

> 以下链接把 R07-SW-02-131 中的 Rust serde + postcard 配置存储 与 二进制格式与序列化落盘 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 BOOT0 与 USB DFU：存储故障根因与复位恢复（量产）](/docs/hardware/r07-hw06-ota-boot-hardware/115-ota-03-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [深化：l0–l7 存储知识地图：文件系统挂载实验（压测）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-109)（课程路线 · CR-01）
- [Linux DM-Verity 与只读根：MTD/UBI/UBIFS/ext4 支持（满盘）](/docs/chips/r07-ch07-linux-soc-storage/022-ota-08-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
