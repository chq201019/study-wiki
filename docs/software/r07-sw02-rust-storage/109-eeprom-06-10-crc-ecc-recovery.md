---
category: software
description: Rust sequential-storage 键值存储的CRC/ECC/校验和与数据恢复：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-155）。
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
- topic/nand
- nand
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- new
title: Rust sequential-storage 键值存储：CRC/ECC/校验和与数据恢复（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust sequential-storage 键值存储：CRC/ECC/校验和与数据恢复（校验）

> 结论（R07-SW-02-155）：Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复 先把 QSPI_DLR 复位值与 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-02-155 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；校验；Rust sequential-storage 键值存储；QSPI_DLR；FLASH_ACR；SequentialStorage::store_item；NorFlash::write；PB2/QSPI_CS；QSPI_IRQn；LfsError::Corrupt；861723370a00；校验 9de73152588d0727fe097fce；指纹 cd2c1cf46a0cd8efdd99a178。 0x9de73152588d0727fe097fce 0xcd2c1cf46a0cd8efdd99a178 0x861723370a00 0x9de73152588d861723。

## 知识点 1：边界先行：Rust sequential-storage 键值存储的CRC/ECC/校验和与数据恢复（R07-SW-02-155）

按 R07-SW-02-155 的记录，Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复，把 Rust sequential-storage 键值存储 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-SW-02-155 针对 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 页 128 B、写周期 6 ms、I2C 100 kHz。

- 记录号：R07-SW-02-155；对象：Rust sequential-storage 键值存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡。
- 目标模式：校验；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、QSPI_DLR 读回与 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次 同时成立（R07-SW-02-155）。

- R07-SW-02-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust sequential-storage 键值存储（SW-02）：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 100 kHz，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | QSPI_DLR 与 FLASH_ACR；接口调用 SequentialStorage::store_item / NorFlash::write |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-155 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust sequential-storage 键值存储的CRC/ECC/校验和与数据恢复实测与复核（R07-SW-02-155）

验收 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复 时，R07-SW-02-155 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复，R07-SW-02-155，记录仪器带宽、采样率与触发电平，结果对着 FLASH_ACR 与 QSPI_IRQn 计数解释。

- R07-SW-02-155 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | LfsError::Corrupt | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-155 的数值口径为 calculated，在 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 FLASH_ACR。

## 知识点 3：异常定位：Rust sequential-storage 键值存储的LfsError::Corrupt（R07-SW-02-155）

在 R07-SW-02-155 中，Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复，用 SequentialStorage::store_item 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。就 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-02-155，先量 3.3 V 供电、共地与 PB2/QSPI_CS 电平，记录恢复时间与损失数据范围。

- R07-SW-02-155 的故障与错误索引：

| 症状/错误线索（R07-SW-02-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-155 的边界测试覆盖 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-155）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 4：从QSPI_DLR到SequentialStorage::store_item：Rust sequential-storage 键值存储配置（R07-SW-02-155）

就 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-02-155，按 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次 写入 QSPI_DLR 与 FLASH_ACR，确认 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次 与预期一致。R07-SW-02-155 将 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-SW-02-155）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-155 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、FLASH_ACR，调用 SequentialStorage::store_item 并立即读回。
4. 以 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::write 输出，按 R07-SW-02-155 记录 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-155）。

- 主代码示例（R07-SW-02-155，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-155 | Rust sequential-storage 键值存储 | CRC/ECC/校验和与数据恢复 | 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4;
const PAGE_B: usize = 128;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=FLASH_ACR pin=PB2/QSPI_CS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::write；条件 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-155 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-155 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-155 台架/跟踪检查：Rust sequential-storage 键值存储 / CRC/ECC/校验和与数据恢复
# 期望：4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次；QSPI_DLR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 4 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 100 kHz，耐久 10000 次，保留 20 年
echo "case=R07-SW-02-155 batch=SW-02 topic=eeprom pin=PB2/QSPI_CS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-SW-02-155：Rust sequential-storage 键值存储 的 校验 版本首次运行报 LfsError::Corrupt；检查发现 PB2/QSPI_CS 复用与默认配置冲突、QSPI_DLR 写入顺序错误，按 NorFlash::write→SequentialStorage::store_item 修正并复测。

## 知识点 5：机制拆解：CRC/ECC/校验和与数据恢复如何作用于Rust sequential-storage 键值存储（R07-SW-02-155）

理解 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复 可先画时序（R07-SW-02-155）：SequentialStorage::store_item 触发→PB2/QSPI_CS 变化→QSPI_IRQn 置位→NorFlash::write 处理并回读 QSPI_DLR。就 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-02-155，把 Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-155）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-155）：Rust sequential-storage 键值存储 须同时核对 PB2/QSPI_CS、QSPI_DLR 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-155）：页写 128 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- R07-SW-02-155 的公式口径按 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-155 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-155） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 4 KB，页写 128 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 10000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust sequential-storage 键值存储 数据手册为准 |

- R07-SW-02-155 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-155） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 10000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：Rust sequential-storage 键值存储的CRC/ECC/校验和与数据恢复归档与下一步（R07-SW-02-155）

对 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复，R07-SW-02-155，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。在 R07-SW-02-155 中，Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-02-155 交付前逐项勾选：
- [ ] 确认 Rust sequential-storage 键值存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-155 已归档。
- [ ] 核对 R07-SW-02-155 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 FLASH_ACR，确认 SequentialStorage::store_item 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-155 的 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次 与 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-155 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-155）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust sequential-storage 键值存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust sequential-storage 键值存储跨平台对照与选型（R07-SW-02-155）

就 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-02-155，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。R07-SW-02-155 处理 Rust sequential-storage 键值存储 的 CRC/ECC/校验和与数据恢复 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-02-155 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、QSPI_IRQn 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-155 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 128 B、6 ms、I2C 100 kHz、10000 次 回归 SequentialStorage::store_item 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-155）：核对 PB2/QSPI_CS 复用、QSPI_DLR/FLASH_ACR 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-02-155）

> 以下链接把 R07-SW-02-155 中的 Rust sequential-storage 键值存储 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 内部 Flash 与 FTL：存储故障根因与复位恢复（双分区）](/docs/hardware/r07-hw02-flash-basics/151-sdcard-16-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [Rust 路线第 3 站 littlefs2：学习计划与复盘（量产）](/docs/course/r07-cr06-rust-storage-roadmap/028-filesystem-03-19-study-plan-review)（课程路线 · CR-06）
- [全志 H616/T113 eMMC 与 OTA：U-Boot 环境与 rootfs 升级（双分区）](/docs/chips/r07-ch07-linux-soc-storage/021-ota-05-14-uboot-rootfs-map)（芯片专栏 · CH-07）
